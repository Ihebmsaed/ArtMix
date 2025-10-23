/**
 * Slider personnalisé avec label et valeur
 */

import { motion } from 'framer-motion';

export default function Slider({ 
  label, 
  value, 
  onChange, 
  min = 0, 
  max = 10, 
  step = 1,
  icon,
  color = 'purple'
}) {
  const percentage = ((value - min) / (max - min)) * 100;

  const colorClasses = {
    purple: 'bg-gradient-to-r from-purple-500 to-blue-500',
    pink: 'bg-gradient-to-r from-pink-500 to-rose-500',
    green: 'bg-gradient-to-r from-green-500 to-emerald-500',
    orange: 'bg-gradient-to-r from-orange-500 to-amber-500',
  };

  return (
    <div className="space-y-2">
      <div className="flex items-center justify-between">
        <label className="flex items-center space-x-2 text-sm font-medium text-gray-700 dark:text-gray-300">
          {icon && <span className="text-gray-500">{icon}</span>}
          <span>{label}</span>
        </label>
        <span className="text-sm font-bold text-gray-900 dark:text-white">
          {value}
        </span>
      </div>

      <div className="relative">
        {/* Track */}
        <div className="h-2 bg-gray-200 dark:bg-gray-700 rounded-full overflow-hidden">
          {/* Fill */}
          <motion.div
            className={`h-full ${colorClasses[color]}`}
            initial={{ width: 0 }}
            animate={{ width: `${percentage}%` }}
            transition={{ duration: 0.2 }}
          />
        </div>

        {/* Slider input */}
        <input
          type="range"
          min={min}
          max={max}
          step={step}
          value={value}
          onChange={(e) => onChange(Number(e.target.value))}
          className="absolute inset-0 w-full h-2 opacity-0 cursor-pointer"
        />

        {/* Thumb indicator */}
        <motion.div
          className={`absolute top-1/2 -translate-y-1/2 w-4 h-4 ${colorClasses[color]} rounded-full shadow-lg border-2 border-white dark:border-gray-800 pointer-events-none`}
          style={{ left: `calc(${percentage}% - 8px)` }}
          animate={{ left: `calc(${percentage}% - 8px)` }}
        />
      </div>

      {/* Min/Max labels */}
      <div className="flex justify-between text-xs text-gray-500 dark:text-gray-400">
        <span>{min}</span>
        <span>{max}</span>
      </div>
    </div>
  );
}
