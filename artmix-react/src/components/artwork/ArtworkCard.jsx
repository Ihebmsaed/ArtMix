/**
 * Composant carte d'œuvre d'art avec hover effects
 */

import { motion } from 'framer-motion';
import { Eye, Heart, User, Calendar } from 'lucide-react';
import Badge from '../ui/Badge';

export default function ArtworkCard({ artwork, onClick }) {
  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('fr-FR', { 
      day: 'numeric', 
      month: 'short', 
      year: 'numeric' 
    });
  };

  const styleColors = {
    abstract: 'primary',
    surreal: 'warning',
    geometric: 'info',
    impressionist: 'success',
    minimalist: 'default',
    cyberpunk: 'danger',
    nature: 'success',
    cosmic: 'primary',
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      whileHover={{ y: -8 }}
      transition={{ duration: 0.3 }}
      onClick={onClick}
      className="group relative bg-white dark:bg-gray-800 rounded-2xl overflow-hidden shadow-lg hover:shadow-2xl transition-all duration-300 cursor-pointer"
    >
      {/* Image */}
      <div className="relative aspect-square overflow-hidden bg-gray-100 dark:bg-gray-900">
        <img
          src={artwork.image}
          alt={artwork.title}
          className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110"
          onError={(e) => {
            e.target.src = 'https://via.placeholder.com/400x400?text=Art';
          }}
        />
        
        {/* Overlay on hover */}
        <div className="absolute inset-0 bg-gradient-to-t from-black/80 via-black/40 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex flex-col justify-end p-4">
          <div className="flex items-center space-x-4 text-white text-sm">
            <div className="flex items-center space-x-1">
              <Eye className="h-4 w-4" />
              <span>{artwork.customization_count || 0}</span>
            </div>
            <div className="flex items-center space-x-1">
              <Heart className="h-4 w-4" />
              <span>0</span>
            </div>
          </div>
        </div>

        {/* Badge style */}
        <div className="absolute top-3 right-3">
          <Badge variant={styleColors[artwork.style] || 'default'} size="sm">
            {artwork.style}
          </Badge>
        </div>
      </div>

      {/* Content */}
      <div className="p-4">
        <h3 className="text-lg font-bold text-gray-900 dark:text-white mb-2 line-clamp-1">
          {artwork.title}
        </h3>
        
        {artwork.description && (
          <p className="text-sm text-gray-600 dark:text-gray-400 mb-3 line-clamp-2">
            {artwork.description}
          </p>
        )}

        {/* Footer */}
        <div className="flex items-center justify-between text-xs text-gray-500 dark:text-gray-400">
          <div className="flex items-center space-x-1">
            <User className="h-3 w-3" />
            <span className="line-clamp-1">{artwork.creator_name || 'Anonyme'}</span>
          </div>
          <div className="flex items-center space-x-1">
            <Calendar className="h-3 w-3" />
            <span>{formatDate(artwork.created_at)}</span>
          </div>
        </div>
      </div>
    </motion.div>
  );
}
