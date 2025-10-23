/**
 * Composant Card avec animations et effets
 */

import { motion } from 'framer-motion';

export default function Card({
  children,
  variant = 'default',
  hover = true,
  className = '',
  onClick,
  ...props
}) {
  const baseStyles = 'rounded-2xl shadow-lg transition-all duration-300';
  
  const variants = {
    default: 'bg-white dark:bg-gray-800',
    gradient: 'bg-gradient-to-br from-purple-50 to-blue-50 dark:from-purple-900/20 dark:to-blue-900/20',
    glass: 'bg-white/80 dark:bg-gray-800/80 backdrop-blur-lg',
    bordered: 'bg-white dark:bg-gray-800 border-2 border-purple-200 dark:border-purple-800',
  };
  
  const hoverStyles = hover ? 'hover:shadow-2xl hover:-translate-y-1' : '';

  const cardContent = (
    <div 
      className={`${baseStyles} ${variants[variant]} ${hoverStyles} ${className}`}
      onClick={onClick}
      {...props}
    >
      {children}
    </div>
  );

  if (hover) {
    return (
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        whileHover={{ y: -4 }}
        transition={{ duration: 0.3 }}
      >
        {cardContent}
      </motion.div>
    );
  }

  return cardContent;
}

Card.Header = function CardHeader({ children, className = '' }) {
  return (
    <div className={`px-6 py-4 border-b border-gray-200 dark:border-gray-700 ${className}`}>
      {children}
    </div>
  );
};

Card.Body = function CardBody({ children, className = '' }) {
  return (
    <div className={`px-6 py-4 ${className}`}>
      {children}
    </div>
  );
};

Card.Footer = function CardFooter({ children, className = '' }) {
  return (
    <div className={`px-6 py-4 border-t border-gray-200 dark:border-gray-700 ${className}`}>
      {children}
    </div>
  );
};
