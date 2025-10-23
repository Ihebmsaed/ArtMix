/**
 * Modal lightbox pour afficher une œuvre en détail
 */

import { useState } from 'react';
import Modal from '../ui/Modal';
import Button from '../ui/Button';
import Badge from '../ui/Badge';
import { Download, Heart, Share2, User, Calendar, Palette, X } from 'lucide-react';
import { motion } from 'framer-motion';
import toast from 'react-hot-toast';

export default function ArtworkModal({ artwork, isOpen, onClose }) {
  const [isLiked, setIsLiked] = useState(false);

  if (!artwork) return null;

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('fr-FR', { 
      day: 'numeric', 
      month: 'long', 
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const handleDownload = () => {
    toast.success('Téléchargement démarré !');
    // TODO: Implémenter le téléchargement réel
  };

  const handleShare = () => {
    if (navigator.share) {
      navigator.share({
        title: artwork.title,
        text: artwork.description,
        url: window.location.href,
      }).then(() => {
        toast.success('Partagé avec succès !');
      }).catch(() => {
        toast.error('Erreur lors du partage');
      });
    } else {
      navigator.clipboard.writeText(window.location.href);
      toast.success('Lien copié dans le presse-papier !');
    }
  };

  const handleLike = () => {
    setIsLiked(!isLiked);
    toast.success(isLiked ? 'Retiré des favoris' : 'Ajouté aux favoris');
  };

  return (
    <Modal isOpen={isOpen} onClose={onClose} size="xl">
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Image */}
        <div className="relative aspect-square bg-gray-100 dark:bg-gray-900 rounded-xl overflow-hidden">
          <img
            src={artwork.image}
            alt={artwork.title}
            className="w-full h-full object-cover"
            onError={(e) => {
              e.target.src = 'https://via.placeholder.com/600x600?text=Art';
            }}
          />
          
          {/* Action buttons on image */}
          <div className="absolute top-4 right-4 flex flex-col space-y-2">
            <motion.button
              whileHover={{ scale: 1.1 }}
              whileTap={{ scale: 0.9 }}
              onClick={handleLike}
              className={`p-3 rounded-full backdrop-blur-md transition ${
                isLiked 
                  ? 'bg-red-500 text-white' 
                  : 'bg-white/80 text-gray-700 hover:bg-white'
              }`}
            >
              <Heart className={`h-5 w-5 ${isLiked ? 'fill-current' : ''}`} />
            </motion.button>
            
            <motion.button
              whileHover={{ scale: 1.1 }}
              whileTap={{ scale: 0.9 }}
              onClick={handleDownload}
              className="p-3 rounded-full bg-white/80 backdrop-blur-md text-gray-700 hover:bg-white transition"
            >
              <Download className="h-5 w-5" />
            </motion.button>
            
            <motion.button
              whileHover={{ scale: 1.1 }}
              whileTap={{ scale: 0.9 }}
              onClick={handleShare}
              className="p-3 rounded-full bg-white/80 backdrop-blur-md text-gray-700 hover:bg-white transition"
            >
              <Share2 className="h-5 w-5" />
            </motion.button>
          </div>
        </div>

        {/* Details */}
        <div className="flex flex-col">
          {/* Header */}
          <div className="mb-6">
            <div className="flex items-start justify-between mb-3">
              <h2 className="text-3xl font-bold text-gray-900 dark:text-white">
                {artwork.title}
              </h2>
              <Badge variant="primary" size="lg">
                {artwork.style}
              </Badge>
            </div>
            
            {artwork.description && (
              <p className="text-gray-600 dark:text-gray-400 leading-relaxed">
                {artwork.description}
              </p>
            )}
          </div>

          {/* Info cards */}
          <div className="space-y-4 mb-6">
            {/* Creator */}
            <div className="flex items-center p-4 bg-gray-50 dark:bg-gray-900 rounded-xl">
              <div className="p-3 bg-gradient-to-br from-purple-500 to-blue-500 rounded-lg mr-3">
                <User className="h-5 w-5 text-white" />
              </div>
              <div>
                <p className="text-xs text-gray-500 dark:text-gray-400">Créé par</p>
                <p className="font-semibold text-gray-900 dark:text-white">
                  {artwork.creator_name || 'Anonyme'}
                </p>
              </div>
            </div>

            {/* Date */}
            <div className="flex items-center p-4 bg-gray-50 dark:bg-gray-900 rounded-xl">
              <div className="p-3 bg-gradient-to-br from-blue-500 to-cyan-500 rounded-lg mr-3">
                <Calendar className="h-5 w-5 text-white" />
              </div>
              <div>
                <p className="text-xs text-gray-500 dark:text-gray-400">Date de création</p>
                <p className="font-semibold text-gray-900 dark:text-white">
                  {formatDate(artwork.created_at)}
                </p>
              </div>
            </div>

            {/* Parameters */}
            {artwork.generation_parameters && (
              <div className="p-4 bg-gray-50 dark:bg-gray-900 rounded-xl">
                <div className="flex items-center mb-3">
                  <Palette className="h-5 w-5 text-purple-500 mr-2" />
                  <p className="font-semibold text-gray-900 dark:text-white">
                    Paramètres de génération
                  </p>
                </div>
                <div className="space-y-2 text-sm">
                  {artwork.generation_parameters.color_palette && (
                    <div className="flex items-center justify-between">
                      <span className="text-gray-600 dark:text-gray-400">Palette</span>
                      <div className="flex space-x-1">
                        {artwork.generation_parameters.color_palette.split(',').map((color, i) => (
                          <div
                            key={i}
                            className="w-6 h-6 rounded-full border-2 border-white dark:border-gray-800"
                            style={{ backgroundColor: color.trim() }}
                          />
                        ))}
                      </div>
                    </div>
                  )}
                  {artwork.generation_parameters.mood && (
                    <div className="flex items-center justify-between">
                      <span className="text-gray-600 dark:text-gray-400">Ambiance</span>
                      <Badge variant="default" size="sm">
                        {artwork.generation_parameters.mood}
                      </Badge>
                    </div>
                  )}
                  {artwork.generation_parameters.complexity && (
                    <div className="flex items-center justify-between">
                      <span className="text-gray-600 dark:text-gray-400">Complexité</span>
                      <div className="flex items-center">
                        <div className="w-32 h-2 bg-gray-200 dark:bg-gray-700 rounded-full overflow-hidden">
                          <div
                            className="h-full bg-gradient-to-r from-purple-500 to-blue-500"
                            style={{ width: `${(artwork.generation_parameters.complexity / 10) * 100}%` }}
                          />
                        </div>
                        <span className="ml-2 text-gray-900 dark:text-white font-medium">
                          {artwork.generation_parameters.complexity}/10
                        </span>
                      </div>
                    </div>
                  )}
                </div>
              </div>
            )}
          </div>

          {/* Actions */}
          <div className="flex space-x-3 mt-auto">
            <Button variant="primary" className="flex-1">
              Créer une variation
            </Button>
            <Button variant="outline" onClick={onClose}>
              Fermer
            </Button>
          </div>
        </div>
      </div>
    </Modal>
  );
}
