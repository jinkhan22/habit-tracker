import React, { useState } from 'react';
import { View, StyleSheet, ScrollView, Alert } from 'react-native';
import { Text, List, Switch, Button, Divider } from 'react-native-paper';
import { useDispatch, useSelector } from 'react-redux';
import { MaterialIcons } from '@expo/vector-icons';
import { authService } from '../services/authService';
import { logout } from '../redux/slices/authSlice';
import { COLORS, APP_NAME, APP_VERSION } from '../constants/config';

export default function SettingsScreen() {
  const dispatch = useDispatch();
  const { user } = useSelector((state) => state.auth);
  const [notificationsEnabled, setNotificationsEnabled] = useState(true);
  const [darkModeEnabled, setDarkModeEnabled] = useState(false);

  const handleLogout = () => {
    Alert.alert(
      'Logout',
      'Are you sure you want to logout?',
      [
        { text: 'Cancel', style: 'cancel' },
        {
          text: 'Logout',
          style: 'destructive',
          onPress: async () => {
            await authService.logout();
            dispatch(logout());
          },
        },
      ]
    );
  };

  const handleDeleteAccount = () => {
    Alert.alert(
      'Delete Account',
      'Are you sure you want to delete your account? This action cannot be undone and all your data will be permanently deleted.',
      [
        { text: 'Cancel', style: 'cancel' },
        {
          text: 'Delete',
          style: 'destructive',
          onPress: () => {
            // TODO: Implement account deletion
            Alert.alert('Coming Soon', 'Account deletion will be available in a future update.');
          },
        },
      ]
    );
  };

  const handleExportData = () => {
    Alert.alert('Coming Soon', 'Data export will be available in a future update.');
  };

  return (
    <ScrollView style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>Settings</Text>
      </View>

      {/* Profile Section */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>Profile</Text>
        <View style={styles.profileCard}>
          <View style={styles.profileIcon}>
            <MaterialIcons name="person" size={40} color={COLORS.primary} />
          </View>
          <View style={styles.profileInfo}>
            <Text style={styles.profileEmail}>{user?.email}</Text>
            <Text style={styles.profileLabel}>Account Email</Text>
          </View>
        </View>
      </View>

      <Divider style={styles.divider} />

      {/* Preferences Section */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>Preferences</Text>
        
        <List.Item
          title="Notifications"
          description="Receive reminders for your habits"
          left={props => <List.Icon {...props} icon="bell" color={COLORS.primary} />}
          right={() => (
            <Switch
              value={notificationsEnabled}
              onValueChange={setNotificationsEnabled}
              color={COLORS.primary}
            />
          )}
        />

        <List.Item
          title="Dark Mode"
          description="Use dark theme (Coming soon)"
          left={props => <List.Icon {...props} icon="brightness-6" color={COLORS.primary} />}
          right={() => (
            <Switch
              value={darkModeEnabled}
              onValueChange={setDarkModeEnabled}
              color={COLORS.primary}
              disabled
            />
          )}
        />

        <List.Item
          title="Timezone"
          description={user?.timezone || 'UTC'}
          left={props => <List.Icon {...props} icon="schedule" color={COLORS.primary} />}
          onPress={() => Alert.alert('Coming Soon', 'Timezone selection will be available soon.')}
        />
      </View>

      <Divider style={styles.divider} />

      {/* Data Section */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>Data</Text>
        
        <List.Item
          title="Export Data"
          description="Download your habits and completions"
          left={props => <List.Icon {...props} icon="download" color={COLORS.primary} />}
          onPress={handleExportData}
        />

        <List.Item
          title="Backup & Restore"
          description="Backup your data to cloud (Coming soon)"
          left={props => <List.Icon {...props} icon="cloud-upload" color={COLORS.primary} />}
          onPress={() => Alert.alert('Coming Soon', 'Backup feature will be available soon.')}
        />
      </View>

      <Divider style={styles.divider} />

      {/* About Section */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>About</Text>
        
        <List.Item
          title="App Version"
          description={APP_VERSION}
          left={props => <List.Icon {...props} icon="info" color={COLORS.primary} />}
        />

        <List.Item
          title="Privacy Policy"
          description="Read our privacy policy"
          left={props => <List.Icon {...props} icon="privacy-tip" color={COLORS.primary} />}
          onPress={() => Alert.alert('Privacy Policy', 'Privacy policy will be available soon.')}
        />

        <List.Item
          title="Terms of Service"
          description="Read our terms of service"
          left={props => <List.Icon {...props} icon="description" color={COLORS.primary} />}
          onPress={() => Alert.alert('Terms of Service', 'Terms will be available soon.')}
        />

        <List.Item
          title="Help & Support"
          description="Get help or contact support"
          left={props => <List.Icon {...props} icon="help" color={COLORS.primary} />}
          onPress={() => Alert.alert('Support', 'Support will be available soon.')}
        />
      </View>

      <Divider style={styles.divider} />

      {/* Actions */}
      <View style={styles.actions}>
        <Button
          mode="contained"
          onPress={handleLogout}
          style={styles.logoutButton}
          icon="logout"
        >
          Logout
        </Button>

        <Button
          mode="outlined"
          onPress={handleDeleteAccount}
          textColor={COLORS.error}
          style={styles.deleteButton}
          icon="delete-forever"
        >
          Delete Account
        </Button>
      </View>

      {/* Footer */}
      <View style={styles.footer}>
        <Text style={styles.footerText}>
          {APP_NAME} v{APP_VERSION}
        </Text>
        <Text style={styles.footerText}>
          Made with ❤️ for better habits
        </Text>
      </View>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: COLORS.background,
  },
  header: {
    padding: 20,
    paddingTop: 60,
  },
  title: {
    fontSize: 32,
    fontWeight: 'bold',
    color: COLORS.text,
  },
  section: {
    paddingHorizontal: 20,
    paddingVertical: 16,
  },
  sectionTitle: {
    fontSize: 18,
    fontWeight: '600',
    color: COLORS.text,
    marginBottom: 12,
  },
  profileCard: {
    flexDirection: 'row',
    alignItems: 'center',
    backgroundColor: COLORS.surface,
    padding: 20,
    borderRadius: 12,
  },
  profileIcon: {
    width: 64,
    height: 64,
    borderRadius: 32,
    backgroundColor: COLORS.primary + '20',
    justifyContent: 'center',
    alignItems: 'center',
    marginRight: 16,
  },
  profileInfo: {
    flex: 1,
  },
  profileEmail: {
    fontSize: 18,
    fontWeight: '600',
    color: COLORS.text,
    marginBottom: 4,
  },
  profileLabel: {
    fontSize: 14,
    color: COLORS.textSecondary,
  },
  divider: {
    marginVertical: 8,
  },
  actions: {
    padding: 20,
    gap: 12,
  },
  logoutButton: {
    paddingVertical: 6,
  },
  deleteButton: {
    borderColor: COLORS.error,
  },
  footer: {
    padding: 20,
    alignItems: 'center',
    paddingBottom: 40,
  },
  footerText: {
    fontSize: 14,
    color: COLORS.textSecondary,
    marginBottom: 4,
  },
});
