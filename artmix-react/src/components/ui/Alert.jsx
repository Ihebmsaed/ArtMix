/**
 * Composant Alert pour messages et notifications
 */

import { motion, AnimatePresence } from 'framer-motion';
import { AlertCircle, CheckCircle, Info, X, XCircle } from 'lucide-react';

export default function Alert({
  variant = 'info',
  title,
  children,
  onClose,
  className = '',
}) {
  const variants = {
    info: {
      bg: 'bg-blue-50 dark:bg-blue-900/20 border-blue-500',
      icon: <Info className="h-5 w-5 text-blue-600 dark:text-blue-400" />,
      text: 'text-blue-900 dark:text-blue-200',
    },
    success: {
      bg: 'bg-green-50 dark:bg-green-900/20 border-green-500',
      icon: <CheckCircle className="h-5 w-5 text-green-600 dark:text-green-400" />,
      text: 'text-green-900 dark:text-green-200',
    },
    warning: {
      bg: 'bg-yellow-50 dark:bg-yellow-900/20 border-yellow-500',
      icon: <AlertCircle className="h-5 w-5 text-yellow-600 dark:text-yellow-400" />,
      text: 'text-yellow-900 dark:text-yellow-200',
    },
    danger: {
      bg: 'bg-red-50 dark:bg-red-900/20 border-red-500',
      icon: <XCircle className="h-5 w-5 text-red-600 dark:text-red-400" />,
      text: 'text-red-900 dark:text-red-200',
    },
  };

  const config = variants[variant];

  return (
    <motion.div
      initial={{ opacity: 0, y: -10 }}
      animate={{ opacity: 1, y: 0 }}
      exit={{ opacity: 0, y: -10 }}
      className={`flex items-start p-4 rounded-lg border-l-4 ${config.bg} ${className}`}
    >
      <div className="flex-shrink-0">{config.icon}</div>
      
      <div className={`ml-3 flex-1 ${config.text}`}>
        {title && (
          <h3 className="font-semibold mb-1">{title}</h3>
        )}
        <div className="text-sm">{children}</div>
      </div>

      {onClose && (
        <button
          onClick={onClose}
          className={`ml-3 flex-shrink-0 p-1 rounded-lg hover:bg-black/5 dark:hover:bg-white/5 transition ${config.text}`}
        >
          <X className="h-4 w-4" />
        </button>
      )}
    </motion.div>
  );
}
