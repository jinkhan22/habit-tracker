"""
Background task scheduler for automated jobs.
Handles reminder notifications and streak management.
"""
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from datetime import datetime, time as dt_time, date, timedelta
from sqlalchemy.orm import Session
from typing import List
import logging

from .database import SessionLocal
from ..crud import crud_reminder, crud_habit, crud_completion, crud_streak
from ..models.reminder import Reminder

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create scheduler instance
scheduler = AsyncIOScheduler()


def get_db():
    """Get database session for background tasks"""
    db = SessionLocal()
    try:
        return db
    finally:
        pass  # Don't close here, close after use


def send_reminder_notifications():
    """
    Check for due reminders and send notifications.
    Runs every minute to check if any reminders should fire.
    """
    db = get_db()
    try:
        current_time = datetime.now().time()
        current_weekday = datetime.now().weekday()  # 0 = Monday, 6 = Sunday
        
        # Get all enabled reminders
        reminders = crud_reminder.get_all_enabled_reminders(db)
        
        due_reminders = []
        for reminder in reminders:
            # Check if reminder time matches current time (within 1 minute)
            reminder_hour = reminder.time.hour
            reminder_minute = reminder.time.minute
            current_hour = current_time.hour
            current_minute = current_time.minute
            
            # Check if time matches
            time_matches = (reminder_hour == current_hour and 
                          reminder_minute == current_minute)
            
            # Check if today is in the reminder's days_of_week
            day_matches = (not reminder.days_of_week or 
                         current_weekday in reminder.days_of_week)
            
            if time_matches and day_matches:
                due_reminders.append(reminder)
        
        if due_reminders:
            logger.info(f"Found {len(due_reminders)} due reminders")
            
            for reminder in due_reminders:
                # Get habit details
                habit = db.query(crud_habit.Habit).filter(
                    crud_habit.Habit.id == reminder.habit_id
                ).first()
                
                if habit:
                    # In a real app, you would send push notification here
                    # For now, just log it
                    logger.info(
                        f"Reminder: '{habit.name}' for user {habit.user_id} "
                        f"at {reminder.time}"
                    )
                    
                    # TODO: Implement actual notification sending
                    # - Firebase Cloud Messaging (FCM) for mobile
                    # - Email notifications
                    # - SMS notifications
                    # send_push_notification(habit.user_id, habit.name)
        
    except Exception as e:
        logger.error(f"Error in send_reminder_notifications: {e}")
    finally:
        db.close()


def check_and_reset_streaks():
    """
    Check for broken streaks and reset them.
    Runs daily at midnight (per server timezone).
    
    For each habit:
    - Check if it was completed yesterday
    - If not, check if streak should be broken
    - Reset current_streak to 0 if broken
    """
    db = get_db()
    try:
        yesterday = date.today() - timedelta(days=1)
        
        # Get all active habits
        from ..models.habit import Habit
        habits = db.query(Habit).filter(Habit.is_archived == False).all()
        
        broken_streaks = 0
        for habit in habits:
            # Get yesterday's completion
            completion = crud_completion.get_completion_for_date(
                db, habit.id, yesterday
            )
            
            if not completion:
                # Habit was not completed yesterday
                streak = crud_streak.get_or_create_streak(db, habit.id)
                
                if streak.current_streak > 0:
                    # Streak is broken
                    logger.info(
                        f"Breaking streak for habit '{habit.name}' "
                        f"(was {streak.current_streak} days)"
                    )
                    
                    # Reset current streak
                    streak.current_streak = 0
                    db.commit()
                    broken_streaks += 1
                    
                    # TODO: Send "streak broken" notification
                    # send_streak_broken_notification(habit.user_id, habit.name)
        
        if broken_streaks > 0:
            logger.info(f"Reset {broken_streaks} broken streaks")
        else:
            logger.info("No streaks to reset today")
            
    except Exception as e:
        logger.error(f"Error in check_and_reset_streaks: {e}")
    finally:
        db.close()


def send_streak_warnings():
    """
    Send warnings to users who haven't completed their habits today.
    Runs in the evening (e.g., 8 PM) to remind users.
    """
    db = get_db()
    try:
        today = date.today()
        
        # Get all active habits
        from ..models.habit import Habit
        habits = db.query(Habit).filter(Habit.is_archived == False).all()
        
        warnings_sent = 0
        for habit in habits:
            # Check if completed today
            completion = crud_completion.get_completion_for_date(
                db, habit.id, today
            )
            
            if not completion:
                # Not completed yet today
                streak = crud_streak.get_or_create_streak(db, habit.id)
                
                if streak.current_streak > 0:
                    # User has an active streak - warn them!
                    logger.info(
                        f"Warning: '{habit.name}' not completed today "
                        f"(streak: {streak.current_streak} days)"
                    )
                    warnings_sent += 1
                    
                    # TODO: Send "don't break your streak" notification
                    # send_streak_warning_notification(
                    #     habit.user_id, 
                    #     habit.name, 
                    #     streak.current_streak
                    # )
        
        if warnings_sent > 0:
            logger.info(f"Sent {warnings_sent} streak warnings")
            
    except Exception as e:
        logger.error(f"Error in send_streak_warnings: {e}")
    finally:
        db.close()


def cleanup_old_data():
    """
    Optional: Clean up old data periodically.
    Runs weekly to remove old completions, archived habits, etc.
    """
    db = get_db()
    try:
        # Example: Delete completions older than 1 year
        one_year_ago = date.today() - timedelta(days=365)
        
        from ..models.completion import Completion
        old_completions = db.query(Completion).filter(
            Completion.completed_at < one_year_ago
        ).count()
        
        if old_completions > 0:
            logger.info(f"Found {old_completions} old completions (optional cleanup)")
            # Uncomment to actually delete:
            # db.query(Completion).filter(
            #     Completion.completed_at < one_year_ago
            # ).delete()
            # db.commit()
        
    except Exception as e:
        logger.error(f"Error in cleanup_old_data: {e}")
    finally:
        db.close()


def start_scheduler():
    """Initialize and start the scheduler with all jobs"""
    
    # Job 1: Check reminders every minute
    scheduler.add_job(
        send_reminder_notifications,
        trigger='interval',
        minutes=1,
        id='reminder_notifications',
        name='Send reminder notifications',
        replace_existing=True
    )
    logger.info("Scheduled: Reminder notifications (every minute)")
    
    # Job 2: Reset broken streaks at midnight
    scheduler.add_job(
        check_and_reset_streaks,
        trigger=CronTrigger(hour=0, minute=0),
        id='reset_streaks',
        name='Reset broken streaks',
        replace_existing=True
    )
    logger.info("Scheduled: Reset broken streaks (daily at midnight)")
    
    # Job 3: Send streak warnings at 8 PM
    scheduler.add_job(
        send_streak_warnings,
        trigger=CronTrigger(hour=20, minute=0),
        id='streak_warnings',
        name='Send streak warnings',
        replace_existing=True
    )
    logger.info("Scheduled: Streak warnings (daily at 8 PM)")
    
    # Job 4: Weekly cleanup (optional)
    scheduler.add_job(
        cleanup_old_data,
        trigger=CronTrigger(day_of_week='sun', hour=2, minute=0),
        id='cleanup_data',
        name='Cleanup old data',
        replace_existing=True
    )
    logger.info("Scheduled: Data cleanup (weekly on Sunday at 2 AM)")
    
    # Start the scheduler
    scheduler.start()
    logger.info("✓ Scheduler started successfully")


def stop_scheduler():
    """Stop the scheduler gracefully"""
    if scheduler.running:
        scheduler.shutdown()
        logger.info("✓ Scheduler stopped")


# For testing: manually trigger jobs
def trigger_reminders_now():
    """Manually trigger reminder check (for testing)"""
    logger.info("Manually triggering reminder check...")
    send_reminder_notifications()


def trigger_streak_reset_now():
    """Manually trigger streak reset (for testing)"""
    logger.info("Manually triggering streak reset...")
    check_and_reset_streaks()


def trigger_streak_warnings_now():
    """Manually trigger streak warnings (for testing)"""
    logger.info("Manually triggering streak warnings...")
    send_streak_warnings()
