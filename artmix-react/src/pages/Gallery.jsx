/**
 * Page Galerie avec filtres et masonry layout
 */

import { useState, useEffect } from 'react';
import { useQuery } from '@tanstack/react-query';
import { motion } from 'framer-motion';
import { Sparkles, Frown } from 'lucide-react';
import api from '../api/axios';
import ArtworkCard from '../components/artwork/ArtworkCard';
import FilterBar from '../components/artwork/FilterBar';
import ArtworkModal from '../components/artwork/ArtworkModal';
import { LoadingScreen } from '../components/ui/Loading';
import Alert from '../components/ui/Alert';

export default function Gallery() {
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedStyle, setSelectedStyle] = useState('');
  const [selectedArtwork, setSelectedArtwork] = useState(null);
  const [isModalOpen, setIsModalOpen] = useState(false);

  // Fetch artworks
  const { data, isLoading, error } = useQuery({
    queryKey: ['artworks'],
    queryFn: async () => {
      const response = await api.get('/artworks/');
      return response.data;
    },
  });

  // Extraire le tableau d'artworks depuis la réponse paginée
  const artworks = data?.results || [];

  // Filtrage des œuvres
  const filteredArtworks = artworks.filter((artwork) => {
    // Filtre recherche
    if (searchQuery) {
      const query = searchQuery.toLowerCase();
      const matchTitle = artwork.title?.toLowerCase().includes(query);
      const matchDescription = artwork.description?.toLowerCase().includes(query);
      const matchCreator = artwork.creator_name?.toLowerCase().includes(query);
      if (!matchTitle && !matchDescription && !matchCreator) return false;
    }

    // Filtre style
    if (selectedStyle && artwork.style !== selectedStyle) {
      return false;
    }

    return true;
  });

  const handleArtworkClick = (artwork) => {
    setSelectedArtwork(artwork);
    setIsModalOpen(true);
  };

  if (isLoading) {
    return <LoadingScreen message="Chargement de la galerie..." />;
  }

  if (error) {
    return (
      <div className="min-h-screen flex items-center justify-center p-4">
        <Alert variant="danger" title="Erreur de chargement">
          Impossible de charger les œuvres. Veuillez réessayer.
        </Alert>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 via-purple-50 to-blue-50 dark:from-gray-900 dark:via-purple-900/20 dark:to-blue-900/20 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-center mb-12"
        >
          <div className="inline-flex items-center justify-center p-3 bg-gradient-to-br from-purple-500 to-blue-500 rounded-2xl mb-4">
            <Sparkles className="h-8 w-8 text-white" />
          </div>
          <h1 className="text-5xl font-extrabold text-gray-900 dark:text-white mb-4">
            Galerie d'Art IA
          </h1>
          <p className="text-xl text-gray-600 dark:text-gray-400">
            Découvrez des œuvres uniques générées par intelligence artificielle
          </p>
        </motion.div>

        {/* Filters */}
        <FilterBar
          searchQuery={searchQuery}
          onSearchChange={setSearchQuery}
          selectedStyle={selectedStyle}
          onStyleChange={setSelectedStyle}
          resultCount={filteredArtworks.length}
        />

        {/* Gallery Grid */}
        {filteredArtworks.length > 0 ? (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
            {filteredArtworks.map((artwork, index) => (
              <motion.div
                key={artwork.id}
                initial={{ opacity: 0, scale: 0.9 }}
                animate={{ opacity: 1, scale: 1 }}
                transition={{ delay: index * 0.05, duration: 0.3 }}
              >
                <ArtworkCard
                  artwork={artwork}
                  onClick={() => handleArtworkClick(artwork)}
                />
              </motion.div>
            ))}
          </div>
        ) : (
          // Empty state
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="text-center py-20"
          >
            <Frown className="h-16 w-16 text-gray-400 mx-auto mb-4" />
            <h3 className="text-2xl font-bold text-gray-700 dark:text-gray-300 mb-2">
              Aucune œuvre trouvée
            </h3>
            <p className="text-gray-500 dark:text-gray-400">
              Essayez de modifier vos critères de recherche
            </p>
          </motion.div>
        )}

        {/* Lightbox Modal */}
        <ArtworkModal
          artwork={selectedArtwork}
          isOpen={isModalOpen}
          onClose={() => setIsModalOpen(false)}
        />
      </div>
    </div>
  );
}
