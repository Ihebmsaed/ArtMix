/**
 * Barre de filtres pour la galerie
 */

import { useState } from 'react';
import { motion } from 'framer-motion';
import { Search, Filter, X } from 'lucide-react';
import Button from '../ui/Button';
import Input from '../ui/Input';
import Badge from '../ui/Badge';

const STYLES = [
  { value: '', label: 'Tous les styles', emoji: '🎨' },
  { value: 'abstract', label: 'Abstrait', emoji: '🌀' },
  { value: 'surreal', label: 'Surréaliste', emoji: '🌈' },
  { value: 'geometric', label: 'Géométrique', emoji: '📐' },
  { value: 'impressionist', label: 'Impressionniste', emoji: '🖼️' },
  { value: 'minimalist', label: 'Minimaliste', emoji: '⚪' },
  { value: 'cyberpunk', label: 'Cyberpunk', emoji: '🤖' },
  { value: 'nature', label: 'Nature', emoji: '🌿' },
  { value: 'cosmic', label: 'Cosmique', emoji: '🌌' },
];

export default function FilterBar({ 
  searchQuery, 
  onSearchChange, 
  selectedStyle, 
  onStyleChange,
  resultCount 
}) {
  const [isExpanded, setIsExpanded] = useState(false);

  const activeFilters = [
    selectedStyle && STYLES.find(s => s.value === selectedStyle)?.label,
  ].filter(Boolean);

  return (
    <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-lg p-6 mb-8">
      {/* Search bar */}
      <div className="flex items-center space-x-4 mb-4">
        <div className="flex-1">
          <Input
            type="text"
            placeholder="Rechercher une œuvre..."
            value={searchQuery}
            onChange={(e) => onSearchChange(e.target.value)}
            icon={<Search className="h-5 w-5" />}
          />
        </div>
        
        <Button
          variant={isExpanded ? 'primary' : 'outline'}
          onClick={() => setIsExpanded(!isExpanded)}
        >
          <Filter className="h-5 w-5" />
          <span className="ml-2">Filtres</span>
          {activeFilters.length > 0 && (
            <Badge variant="danger" size="sm" className="ml-2">
              {activeFilters.length}
            </Badge>
          )}
        </Button>
      </div>

      {/* Active filters */}
      {activeFilters.length > 0 && (
        <div className="flex flex-wrap gap-2 mb-4">
          {activeFilters.map((filter, index) => (
            <motion.div
              key={index}
              initial={{ scale: 0 }}
              animate={{ scale: 1 }}
            >
              <Badge variant="primary" className="flex items-center space-x-1">
                <span>{filter}</span>
                <button
                  onClick={() => {
                    onStyleChange('');
                  }}
                  className="ml-1 hover:bg-white/20 rounded-full p-0.5"
                >
                  <X className="h-3 w-3" />
                </button>
              </Badge>
            </motion.div>
          ))}
        </div>
      )}

      {/* Expanded filters */}
      {isExpanded && (
        <motion.div
          initial={{ height: 0, opacity: 0 }}
          animate={{ height: 'auto', opacity: 1 }}
          exit={{ height: 0, opacity: 0 }}
          className="border-t border-gray-200 dark:border-gray-700 pt-4"
        >
          {/* Style filter */}
          <div className="mb-4">
            <h4 className="text-sm font-semibold text-gray-700 dark:text-gray-300 mb-3">
              Style artistique
            </h4>
            <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-5 gap-2">
              {STYLES.map((style) => (
                <motion.button
                  key={style.value}
                  whileHover={{ scale: 1.05 }}
                  whileTap={{ scale: 0.95 }}
                  onClick={() => onStyleChange(style.value)}
                  className={`p-3 rounded-xl border-2 transition text-left ${
                    selectedStyle === style.value
                      ? 'border-purple-500 bg-purple-50 dark:bg-purple-900/20'
                      : 'border-gray-200 dark:border-gray-700 hover:border-purple-300 dark:hover:border-purple-700'
                  }`}
                >
                  <div className="text-2xl mb-1">{style.emoji}</div>
                  <div className="text-xs font-medium text-gray-900 dark:text-white">
                    {style.label}
                  </div>
                </motion.button>
              ))}
            </div>
          </div>
        </motion.div>
      )}

      {/* Result count */}
      {resultCount !== undefined && (
        <div className="mt-4 text-sm text-gray-600 dark:text-gray-400">
          {resultCount} œuvre{resultCount > 1 ? 's' : ''} trouvée{resultCount > 1 ? 's' : ''}
        </div>
      )}
    </div>
  );
}
