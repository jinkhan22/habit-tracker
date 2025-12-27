import React, { useState } from 'react';
import {
  View,
  StyleSheet,
  ScrollView,
  TouchableOpacity,
} from 'react-native';
import {
  TextInput,
  Button,
  Text,
  Snackbar,
  SegmentedButtons,
} from 'react-native-paper';
import { MaterialIcons } from '@expo/vector-icons';
import { useDispatch } from 'react-redux';
import { habitService } from '../services/habitService';
import { addHabit } from '../redux/slices/habitsSlice';
import {
  COLORS,
  CATEGORIES,
  HABIT_COLORS,
  HABIT_ICONS,
  FREQUENCIES,
} from '../constants/config';

export default function AddHabitScreen({ navigation, route }) {
  const dispatch = useDispatch();
  const editMode = !!route?.params?.habit;
  const existingHabit = route?.params?.habit;

  const [name, setName] = useState(existingHabit?.name || '');
  const [description, setDescription] = useState(existingHabit?.description || '');
  const [category, setCategory] = useState(existingHabit?.category || 'health');
  const [frequency, setFrequency] = useState(existingHabit?.frequency || 'daily');
  const [color, setColor] = useState(existingHabit?.color || HABIT_COLORS[0]);
  const [icon, setIcon] = useState(existingHabit?.icon || HABIT_ICONS[0]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSave = async () => {
    if (!name.trim()) {
      setError('Please enter a habit name');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const habitData = {
        name: name.trim(),
        description: description.trim(),
        category,
        frequency,
        color,
        icon,
      };

      if (editMode) {
        await habitService.updateHabit(existingHabit.id, habitData);
      } else {
        const newHabit = await habitService.createHabit(habitData);
        dispatch(addHabit(newHabit));
      }

      navigation.goBack();
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to save habit');
    } finally {
      setLoading(false);
    }
  };

  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <TouchableOpacity onPress={() => navigation.goBack()}>
          <MaterialIcons name="close" size={24} color={COLORS.text} />
        </TouchableOpacity>
        <Text style={styles.headerTitle}>
          {editMode ? 'Edit Habit' : 'New Habit'}
        </Text>
        <View style={{ width: 24 }} />
      </View>

      <ScrollView style={styles.content}>
        <TextInput
          label="Habit Name *"
          value={name}
          onChangeText={setName}
          mode="outlined"
          placeholder="e.g., Morning Exercise"
          style={styles.input}
        />

        <TextInput
          label="Description (Optional)"
          value={description}
          onChangeText={setDescription}
          mode="outlined"
          placeholder="e.g., 30 minutes of cardio"
          multiline
          numberOfLines={3}
          style={styles.input}
        />

        <Text style={styles.sectionTitle}>Category</Text>
        <View style={styles.categoriesContainer}>
          {CATEGORIES.map((cat) => (
            <TouchableOpacity
              key={cat.id}
              style={[
                styles.categoryItem,
                category === cat.id && styles.categoryItemSelected,
              ]}
              onPress={() => setCategory(cat.id)}
            >
              <MaterialIcons
                name={cat.icon}
                size={24}
                color={category === cat.id ? COLORS.primary : COLORS.textSecondary}
              />
              <Text
                style={[
                  styles.categoryText,
                  category === cat.id && styles.categoryTextSelected,
                ]}
              >
                {cat.name}
              </Text>
            </TouchableOpacity>
          ))}
        </View>

        <Text style={styles.sectionTitle}>Frequency</Text>
        <SegmentedButtons
          value={frequency}
          onValueChange={setFrequency}
          buttons={FREQUENCIES.map(f => ({ value: f.value, label: f.label }))}
          style={styles.segmented}
        />

        <Text style={styles.sectionTitle}>Color</Text>
        <View style={styles.colorsContainer}>
          {HABIT_COLORS.map((c) => (
            <TouchableOpacity
              key={c}
              style={[
                styles.colorItem,
                { backgroundColor: c },
                color === c && styles.colorItemSelected,
              ]}
              onPress={() => setColor(c)}
            />
          ))}
        </View>

        <Text style={styles.sectionTitle}>Icon</Text>
        <View style={styles.iconsContainer}>
          {HABIT_ICONS.map((i) => (
            <TouchableOpacity
              key={i}
              style={[
                styles.iconItem,
                icon === i && styles.iconItemSelected,
              ]}
              onPress={() => setIcon(i)}
            >
              <MaterialIcons
                name={i}
                size={28}
                color={icon === i ? COLORS.primary : COLORS.textSecondary}
              />
            </TouchableOpacity>
          ))}
        </View>

        <Button
          mode="contained"
          onPress={handleSave}
          loading={loading}
          disabled={loading}
          style={styles.saveButton}
        >
          {editMode ? 'Update Habit' : 'Create Habit'}
        </Button>
      </ScrollView>

      <Snackbar
        visible={!!error}
        onDismiss={() => setError('')}
        duration={3000}
      >
        {error}
      </Snackbar>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: COLORS.background,
  },
  header: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    padding: 16,
    paddingTop: 60,
    backgroundColor: COLORS.surface,
    borderBottomWidth: 1,
    borderBottomColor: COLORS.border,
  },
  headerTitle: {
    fontSize: 18,
    fontWeight: '600',
    color: COLORS.text,
  },
  content: {
    flex: 1,
    padding: 20,
  },
  input: {
    marginBottom: 16,
  },
  sectionTitle: {
    fontSize: 16,
    fontWeight: '600',
    color: COLORS.text,
    marginTop: 8,
    marginBottom: 12,
  },
  categoriesContainer: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    gap: 8,
    marginBottom: 16,
  },
  categoryItem: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 6,
    paddingHorizontal: 12,
    paddingVertical: 8,
    borderRadius: 20,
    backgroundColor: COLORS.surface,
    borderWidth: 1,
    borderColor: COLORS.border,
  },
  categoryItemSelected: {
    backgroundColor: COLORS.primary + '20',
    borderColor: COLORS.primary,
  },
  categoryText: {
    fontSize: 14,
    color: COLORS.textSecondary,
  },
  categoryTextSelected: {
    color: COLORS.primary,
    fontWeight: '600',
  },
  segmented: {
    marginBottom: 16,
  },
  colorsContainer: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    gap: 12,
    marginBottom: 16,
  },
  colorItem: {
    width: 48,
    height: 48,
    borderRadius: 24,
    borderWidth: 3,
    borderColor: 'transparent',
  },
  colorItemSelected: {
    borderColor: COLORS.text,
  },
  iconsContainer: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    gap: 8,
    marginBottom: 24,
  },
  iconItem: {
    width: 56,
    height: 56,
    borderRadius: 12,
    backgroundColor: COLORS.surface,
    justifyContent: 'center',
    alignItems: 'center',
    borderWidth: 2,
    borderColor: 'transparent',
  },
  iconItemSelected: {
    borderColor: COLORS.primary,
    backgroundColor: COLORS.primary + '20',
  },
  saveButton: {
    marginTop: 8,
    marginBottom: 32,
    paddingVertical: 6,
  },
});
