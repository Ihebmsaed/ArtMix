/**
 * Color Picker avec palette prédéfinie
 */

import { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Palette, Plus, X } from 'lucide-react';

const PRESET_COLORS = [
  '#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8',
  '#F7DC6F', '#BB8FCE', '#85C1E2', '#F8B500', '#52B788',
  '#E63946', '#457B9D', '#8338EC', '#FB5607', '#06FFA5',
  '#FF006E', '#8338EC', '#3A86FF', '#FFBE0B', '#06FFA5'
];

export default function ColorPicker({ colors = [], onChange, maxColors = 5 }) {
  const [isPickerOpen, setIsPickerOpen] = useState(false);

  const addColor = (color) => {
    if (colors.length < maxColors && !colors.includes(color)) {
      onChange([...colors, color]);
    }
  };

  const removeColor = (index) => {
    onChange(colors.filter((_, i) => i !== index));
  };

  return (
    <div className="space-y-3">
      <div className="flex items-center justify-between">
        <label className="text-sm font-medium text-gray-700 dark:text-gray-300">
          Palette de couleurs ({colors.length}/{maxColors})
        </label>
        <button
          onClick={() => setIsPickerOpen(!isPickerOpen)}
          className="flex items-center space-x-1 text-sm text-purple-600 dark:text-purple-400 hover:text-purple-700 dark:hover:text-purple-300 transition"
        >
          <Palette className="h-4 w-4" />
          <span>{isPickerOpen ? 'Fermer' : 'Choisir'}</span>
        </button>
      </div>

      {/* Selected colors */}
      <div className="flex flex-wrap gap-2">
        {colors.map((color, index) => (
          <motion.div
            key={index}
            initial={{ scale: 0 }}
            animate={{ scale: 1 }}
            exit={{ scale: 0 }}
            className="relative group"
          >
            <div
              className="w-12 h-12 rounded-lg border-2 border-white dark:border-gray-700 shadow-md cursor-pointer transition transform hover:scale-110"
              style={{ backgroundColor: color }}
            />
            <button
              onClick={() => removeColor(index)}
              className="absolute -top-2 -right-2 w-5 h-5 bg-red-500 rounded-full flex items-center justify-center opacity-0 group-hover:opacity-100 transition"
            >
              <X className="h-3 w-3 text-white" />
            </button>
          </motion.div>
        ))}

        {/* Add button */}
        {colors.length < maxColors && (
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => setIsPickerOpen(true)}
            className="w-12 h-12 rounded-lg border-2 border-dashed border-gray-300 dark:border-gray-600 flex items-center justify-center hover:border-purple-500 dark:hover:border-purple-400 transition"
          >
            <Plus className="h-5 w-5 text-gray-400 dark:text-gray-500" />
          </motion.button>
        )}
      </div>

      {/* Color picker */}
      <AnimatePresence>
        {isPickerOpen && (
          <motion.div
            initial={{ height: 0, opacity: 0 }}
            animate={{ height: 'auto', opacity: 1 }}
            exit={{ height: 0, opacity: 0 }}
            className="overflow-hidden"
          >
            <div className="p-4 bg-gray-50 dark:bg-gray-900 rounded-lg">
              <p className="text-xs text-gray-600 dark:text-gray-400 mb-3">
                Sélectionnez jusqu'à {maxColors} couleurs
              </p>
              <div className="grid grid-cols-10 gap-2">
                {PRESET_COLORS.map((color, index) => (
                  <motion.button
                    key={index}
                    whileHover={{ scale: 1.15 }}
                    whileTap={{ scale: 0.9 }}
                    onClick={() => addColor(color)}
                    disabled={colors.includes(color) || colors.length >= maxColors}
                    className={`w-8 h-8 rounded-md border-2 transition ${
                      colors.includes(color)
                        ? 'border-green-500 opacity-50 cursor-not-allowed'
                        : 'border-white dark:border-gray-700 hover:border-purple-500 cursor-pointer'
                    }`}
                    style={{ backgroundColor: color }}
                  />
                ))}
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}
