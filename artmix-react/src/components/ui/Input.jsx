/**
 * Composant Input avec label flottant et validations
 */

import { useState } from 'react';
import { motion } from 'framer-motion';

export default function Input({
  label,
  type = 'text',
  icon,
  error,
  helperText,
  className = '',
  required = false,
  ...props
}) {
  const [isFocused, setIsFocused] = useState(false);
  const [hasValue, setHasValue] = useState(false);

  const handleFocus = () => setIsFocused(true);
  const handleBlur = (e) => {
    setIsFocused(false);
    setHasValue(!!e.target.value);
  };

  return (
    <div className={`relative ${className}`}>
      {/* Input container */}
      <div className="relative">
        {icon && (
          <div className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400">
            {icon}
          </div>
        )}
        
        <input
          type={type}
          onFocus={handleFocus}
          onBlur={handleBlur}
          className={`
            w-full px-4 py-3 
            ${icon ? 'pl-10' : 'pl-4'}
            ${label ? 'pt-6' : 'pt-3'}
            border-2 rounded-lg
            bg-white dark:bg-gray-800
            text-gray-900 dark:text-white
            transition-all duration-200
            focus:outline-none
            ${error 
              ? 'border-red-500 focus:border-red-600 focus:ring-2 focus:ring-red-200' 
              : 'border-gray-300 dark:border-gray-600 focus:border-purple-500 focus:ring-2 focus:ring-purple-200 dark:focus:ring-purple-800'
            }
          `}
          {...props}
        />
        
        {/* Label flottant */}
        {label && (
          <motion.label
            initial={false}
            animate={{
              top: isFocused || hasValue || props.value ? '0.5rem' : '50%',
              fontSize: isFocused || hasValue || props.value ? '0.75rem' : '1rem',
              y: isFocused || hasValue || props.value ? 0 : '-50%',
            }}
            transition={{ duration: 0.2 }}
            className={`
              absolute left-4 ${icon ? 'left-10' : 'left-4'}
              pointer-events-none
              ${error ? 'text-red-500' : 'text-gray-500 dark:text-gray-400'}
              ${isFocused && !error ? 'text-purple-600 dark:text-purple-400' : ''}
            `}
          >
            {label} {required && <span className="text-red-500">*</span>}
          </motion.label>
        )}
      </div>
      
      {/* Messages d'erreur ou aide */}
      {(error || helperText) && (
        <motion.p
          initial={{ opacity: 0, y: -10 }}
          animate={{ opacity: 1, y: 0 }}
          className={`mt-1.5 text-sm ${error ? 'text-red-500' : 'text-gray-500 dark:text-gray-400'}`}
        >
          {error || helperText}
        </motion.p>
      )}
    </div>
  );
}
