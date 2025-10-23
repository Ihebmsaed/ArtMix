/**
 * Composants de chargement animés
 */

import { motion } from 'framer-motion';
import { Loader2, Sparkles } from 'lucide-react';

// Spinner simple
export function Spinner({ size = 'md', className = '' }) {
  const sizes = {
    sm: 'h-4 w-4',
    md: 'h-8 w-8',
    lg: 'h-12 w-12',
    xl: 'h-16 w-16',
  };

  return (
    <Loader2 className={`animate-spin ${sizes[size]} ${className}`} />
  );
}

// Loading fullscreen
export function LoadingScreen({ message = 'Chargement...' }) {
  return (
    <div className="fixed inset-0 bg-gradient-to-br from-purple-900 via-blue-900 to-indigo-900 flex items-center justify-center z-50">
      <div className="text-center">
        <motion.div
          animate={{
            rotate: 360,
            scale: [1, 1.2, 1],
          }}
          transition={{
            rotate: { duration: 2, repeat: Infinity, ease: 'linear' },
            scale: { duration: 1, repeat: Infinity },
          }}
          className="mx-auto mb-6"
        >
          <Sparkles className="h-16 w-16 text-purple-300" />
        </motion.div>
        
        <motion.h2
          animate={{ opacity: [0.5, 1, 0.5] }}
          transition={{ duration: 2, repeat: Infinity }}
          className="text-2xl font-bold text-white mb-2"
        >
          {message}
        </motion.h2>
        
        <div className="flex space-x-2 justify-center">
          {[0, 1, 2].map((i) => (
            <motion.div
              key={i}
              animate={{ y: [0, -10, 0] }}
              transition={{
                duration: 0.6,
                repeat: Infinity,
                delay: i * 0.2,
              }}
              className="w-2 h-2 bg-purple-300 rounded-full"
            />
          ))}
        </div>
      </div>
    </div>
  );
}

// Skeleton loader pour contenu
export function Skeleton({ className = '', variant = 'default' }) {
  const variants = {
    default: 'h-4 bg-gray-200 dark:bg-gray-700',
    circle: 'rounded-full bg-gray-200 dark:bg-gray-700',
    rect: 'bg-gray-200 dark:bg-gray-700',
  };

  return (
    <div className={`animate-pulse rounded ${variants[variant]} ${className}`} />
  );
}

// Loading Overlay
export function LoadingOverlay({ message }) {
  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
      className="absolute inset-0 bg-black/50 backdrop-blur-sm flex items-center justify-center rounded-lg z-10"
    >
      <div className="bg-white dark:bg-gray-800 rounded-xl p-6 shadow-2xl text-center">
        <Spinner size="lg" className="mx-auto mb-4 text-purple-600" />
        {message && (
          <p className="text-gray-900 dark:text-white font-medium">{message}</p>
        )}
      </div>
    </motion.div>
  );
}

export default Spinner;
