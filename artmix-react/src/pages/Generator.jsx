/**
 * Page Générateur d'Art IA - Interface interactive
 */

import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Sparkles, Wand2, Image as ImageIcon, Zap, Heart, MessageCircle } from 'lucide-react';
import { useMutation } from '@tanstack/react-query';
import toast from 'react-hot-toast';
import api from '../api/axios';
import { useAuth } from '../context/AuthContext';
import Button from '../components/ui/Button';
import Card from '../components/ui/Card';
import Input from '../components/ui/Input';
import Slider from '../components/ui/Slider';
import ColorPicker from '../components/ui/ColorPicker';
import Badge from '../components/ui/Badge';
import { LoadingOverlay } from '../components/ui/Loading';

const STYLES = [
  { value: 'abstract', label: 'Abstrait', emoji: '🌀', description: 'Formes et couleurs libres' },
  { value: 'surreal', label: 'Surréaliste', emoji: '🌈', description: 'Imagination débridée' },
  { value: 'geometric', label: 'Géométrique', emoji: '📐', description: 'Formes mathématiques' },
  { value: 'impressionist', label: 'Impressionniste', emoji: '🖼️', description: 'Style peinture' },
  { value: 'minimalist', label: 'Minimaliste', emoji: '⚪', description: 'Épuré et simple' },
  { value: 'cyberpunk', label: 'Cyberpunk', emoji: '🤖', description: 'Futuriste et néon' },
  { value: 'nature', label: 'Nature', emoji: '🌿', description: 'Organique et naturel' },
  { value: 'cosmic', label: 'Cosmique', emoji: '🌌', description: 'Espace et étoiles' },
];

const MOODS = [
  { value: 'energique', label: 'Énergique', icon: '⚡' },
  { value: 'calme', label: 'Calme', icon: '🌊' },
  { value: 'mystérieux', label: 'Mystérieux', icon: '🌙' },
  { value: 'joyeux', label: 'Joyeux', icon: '☀️' },
  { value: 'sombre', label: 'Sombre', icon: '🌑' },
];

export default function Generator() {
  const navigate = useNavigate();
  const { isAuthenticated } = useAuth();

  const [formData, setFormData] = useState({
    title: '',
    description: '',
    style: 'abstract',
    colors: ['#FF6B6B', '#4ECDC4', '#45B7D1'],
    mood: 'energique',
    complexity: 5,
  });

  const [generatedImage, setGeneratedImage] = useState(null);

  // Mutation pour générer l'artwork
  const generateMutation = useMutation({
    mutationFn: async (data) => {
      const response = await api.post('/artworks/', {
        title: data.title || `Œuvre ${data.style}`,
        description: data.description,
        style: data.style,
        color_palette: data.colors.join(','),
        mood: data.mood,
        complexity: data.complexity,
      });
      return response.data;
    },
    onSuccess: (data) => {
      console.log('🎨 Artwork généré:', data);
      console.log('📸 URL de l\'image:', data.image);
      console.log('✅ Type de l\'image:', typeof data.image);
      setGeneratedImage(data);
      toast.success('🎨 Artwork généré avec succès !');
    },
    onError: (error) => {
      console.error('❌ Erreur génération:', error);
      toast.error(error.response?.data?.message || 'Erreur lors de la génération');
    },
  });

  const handleGenerate = () => {
    if (!isAuthenticated) {
      toast.error('Vous devez être connecté pour générer une œuvre');
      navigate('/login');
      return;
    }

    if (!formData.title) {
      toast.error('Veuillez donner un titre à votre œuvre');
      return;
    }

    generateMutation.mutate(formData);
  };

  const handleReset = () => {
    setFormData({
      title: '',
      description: '',
      style: 'abstract',
      colors: ['#FF6B6B', '#4ECDC4', '#45B7D1'],
      mood: 'energique',
      complexity: 5,
    });
    setGeneratedImage(null);
  };

  const selectedStyleData = STYLES.find(s => s.value === formData.style);

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-50 via-blue-50 to-pink-50 dark:from-gray-900 dark:via-purple-900/20 dark:to-blue-900/20 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          className="text-center mb-12"
        >
          <div className="inline-flex items-center justify-center p-3 bg-gradient-to-br from-purple-500 to-blue-500 rounded-2xl mb-4">
            <Wand2 className="h-8 w-8 text-white" />
          </div>
          <h1 className="text-5xl font-extrabold text-gray-900 dark:text-white mb-4">
            Générateur d'Art IA
          </h1>
          <p className="text-xl text-gray-600 dark:text-gray-400">
            Créez des œuvres uniques avec l'intelligence artificielle
          </p>
        </motion.div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Left: Controls */}
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.1 }}
          >
            <Card variant="default" className="h-full">
              <Card.Header>
                <h2 className="text-2xl font-bold text-gray-900 dark:text-white flex items-center">
                  <Sparkles className="h-6 w-6 mr-2 text-purple-500" />
                  Paramètres de création
                </h2>
              </Card.Header>

              <Card.Body className="space-y-6">
                {/* Title */}
                <Input
                  label="Titre de l'œuvre"
                  name="title"
                  value={formData.title}
                  onChange={(e) => setFormData({ ...formData, title: e.target.value })}
                  placeholder="Ex: Rêve abstrait"
                  icon={<ImageIcon className="h-5 w-5" />}
                />

                {/* Description */}
                <div className="space-y-2">
                  <label className="text-sm font-medium text-gray-700 dark:text-gray-300">
                    Description (optionnelle)
                  </label>
                  <textarea
                    value={formData.description}
                    onChange={(e) => setFormData({ ...formData, description: e.target.value })}
                    placeholder="Décrivez votre vision..."
                    rows={3}
                    className="w-full px-4 py-3 rounded-xl border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-800 text-gray-900 dark:text-white focus:ring-2 focus:ring-purple-500 focus:border-transparent transition"
                  />
                </div>

                {/* Style selection */}
                <div className="space-y-3">
                  <label className="text-sm font-medium text-gray-700 dark:text-gray-300">
                    Style artistique
                  </label>
                  <div className="grid grid-cols-2 gap-3">
                    {STYLES.map((style) => (
                      <motion.button
                        key={style.value}
                        whileHover={{ scale: 1.02 }}
                        whileTap={{ scale: 0.98 }}
                        onClick={() => setFormData({ ...formData, style: style.value })}
                        className={`p-4 rounded-xl border-2 transition text-left ${
                          formData.style === style.value
                            ? 'border-purple-500 bg-purple-50 dark:bg-purple-900/20'
                            : 'border-gray-200 dark:border-gray-700 hover:border-purple-300 dark:hover:border-purple-700'
                        }`}
                      >
                        <div className="text-3xl mb-2">{style.emoji}</div>
                        <div className="text-sm font-semibold text-gray-900 dark:text-white mb-1">
                          {style.label}
                        </div>
                        <div className="text-xs text-gray-600 dark:text-gray-400">
                          {style.description}
                        </div>
                      </motion.button>
                    ))}
                  </div>
                </div>

                {/* Color palette */}
                <ColorPicker
                  colors={formData.colors}
                  onChange={(colors) => setFormData({ ...formData, colors })}
                  maxColors={5}
                />

                {/* Mood */}
                <div className="space-y-3">
                  <label className="text-sm font-medium text-gray-700 dark:text-gray-300">
                    Ambiance
                  </label>
                  <div className="flex flex-wrap gap-2">
                    {MOODS.map((mood) => (
                      <motion.button
                        key={mood.value}
                        whileHover={{ scale: 1.05 }}
                        whileTap={{ scale: 0.95 }}
                        onClick={() => setFormData({ ...formData, mood: mood.value })}
                        className={`px-4 py-2 rounded-full border-2 transition flex items-center space-x-2 ${
                          formData.mood === mood.value
                            ? 'border-purple-500 bg-purple-500 text-white'
                            : 'border-gray-300 dark:border-gray-600 text-gray-700 dark:text-gray-300 hover:border-purple-400'
                        }`}
                      >
                        <span>{mood.icon}</span>
                        <span className="text-sm font-medium">{mood.label}</span>
                      </motion.button>
                    ))}
                  </div>
                </div>

                {/* Complexity slider */}
                <Slider
                  label="Complexité"
                  value={formData.complexity}
                  onChange={(value) => setFormData({ ...formData, complexity: value })}
                  min={1}
                  max={10}
                  icon={<Zap className="h-4 w-4" />}
                  color="purple"
                />
              </Card.Body>

              <Card.Footer>
                <div className="flex space-x-3">
                  <Button
                    variant="primary"
                    size="lg"
                    onClick={handleGenerate}
                    isLoading={generateMutation.isPending}
                    className="flex-1"
                  >
                    <Wand2 className="h-5 w-5 mr-2" />
                    Générer l'œuvre
                  </Button>
                  <Button
                    variant="outline"
                    size="lg"
                    onClick={handleReset}
                    disabled={generateMutation.isPending}
                  >
                    Réinitialiser
                  </Button>
                </div>
              </Card.Footer>
            </Card>
          </motion.div>

          {/* Right: Preview */}
          <motion.div
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.2 }}
          >
            <Card variant="gradient" className="h-full relative">
              {generateMutation.isPending && <LoadingOverlay message="Génération en cours..." />}

              <Card.Header>
                <h2 className="text-2xl font-bold text-white flex items-center">
                  <ImageIcon className="h-6 w-6 mr-2" />
                  Aperçu
                </h2>
              </Card.Header>

              <Card.Body>
                <div className="aspect-square bg-white/10 backdrop-blur-sm rounded-xl overflow-hidden border-2 border-white/20 relative">
                  {generatedImage ? (
                    <>
                      <img
                        src={generatedImage.image}
                        alt={generatedImage.title}
                        className="w-full h-full object-cover"
                        onError={(e) => {
                          console.error('Image loading error:', generatedImage.image);
                          e.target.style.display = 'none';
                          e.target.nextSibling.style.display = 'flex';
                        }}
                        onLoad={() => {
                          console.log('Image loaded successfully:', generatedImage.image);
                        }}
                      />
                      
                      {/* Fallback si l'image ne charge pas */}
                      <div className="hidden w-full h-full flex-col items-center justify-center bg-gradient-to-br from-purple-900/50 to-blue-900/50 p-8">
                        <ImageIcon className="h-24 w-24 text-white/50 mb-4" />
                        <p className="text-white/70 text-center mb-2">Image en cours de chargement...</p>
                        <p className="text-white/50 text-xs text-center">Vérifiez que Django tourne sur le port 8000</p>
                        <a 
                          href={generatedImage.image} 
                          target="_blank" 
                          rel="noopener noreferrer"
                          className="mt-4 px-4 py-2 bg-white/20 hover:bg-white/30 rounded-lg text-white text-sm transition"
                        >
                          Ouvrir l'image directement
                        </a>
                      </div>
                      
                      {/* Overlay info */}
                      <div className="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/80 to-transparent p-6">
                        <h3 className="text-2xl font-bold text-white mb-2">
                          {generatedImage.title}
                        </h3>
                        <div className="flex items-center space-x-2 mb-3">
                          <Badge variant="primary">{selectedStyleData?.label}</Badge>
                          <Badge variant="success">Nouvelle</Badge>
                        </div>
                        <div className="flex items-center space-x-4 text-white/80 text-sm">
                          <button className="flex items-center space-x-1 hover:text-white transition">
                            <Heart className="h-4 w-4" />
                            <span>J'aime</span>
                          </button>
                          <button className="flex items-center space-x-1 hover:text-white transition">
                            <MessageCircle className="h-4 w-4" />
                            <span>Commenter</span>
                          </button>
                        </div>
                      </div>
                    </>
                  ) : (
                    <div className="w-full h-full flex flex-col items-center justify-center p-8 text-center">
                      <div className="w-24 h-24 bg-gradient-to-br from-purple-500/20 to-blue-500/20 rounded-full flex items-center justify-center mb-6">
                        <Sparkles className="h-12 w-12 text-purple-300" />
                      </div>
                      <h3 className="text-2xl font-bold text-white mb-3">
                        Prêt à créer ?
                      </h3>
                      <p className="text-white/70 mb-6">
                        Configurez les paramètres et cliquez sur "Générer" pour créer votre œuvre unique
                      </p>
                      
                      {/* Preview parameters */}
                      <div className="w-full bg-white/10 rounded-xl p-4 space-y-2 text-left">
                        <div className="flex justify-between text-sm">
                          <span className="text-white/60">Style:</span>
                          <span className="text-white font-medium">{selectedStyleData?.label}</span>
                        </div>
                        <div className="flex justify-between text-sm">
                          <span className="text-white/60">Couleurs:</span>
                          <div className="flex space-x-1">
                            {formData.colors.slice(0, 3).map((color, i) => (
                              <div
                                key={i}
                                className="w-4 h-4 rounded-full border border-white/30"
                                style={{ backgroundColor: color }}
                              />
                            ))}
                            {formData.colors.length > 3 && (
                              <span className="text-white/60 text-xs">+{formData.colors.length - 3}</span>
                            )}
                          </div>
                        </div>
                        <div className="flex justify-between text-sm">
                          <span className="text-white/60">Ambiance:</span>
                          <span className="text-white font-medium capitalize">{formData.mood}</span>
                        </div>
                        <div className="flex justify-between text-sm">
                          <span className="text-white/60">Complexité:</span>
                          <span className="text-white font-medium">{formData.complexity}/10</span>
                        </div>
                      </div>
                    </div>
                  )}
                </div>

                {generatedImage && (
                  <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    className="mt-4 flex space-x-3"
                  >
                    <Button
                      variant="success"
                      onClick={() => navigate('/gallery')}
                      className="flex-1"
                    >
                      Voir dans la galerie
                    </Button>
                    <Button
                      variant="outline"
                      onClick={handleReset}
                    >
                      Nouvelle œuvre
                    </Button>
                  </motion.div>
                )}
              </Card.Body>
            </Card>
          </motion.div>
        </div>
      </div>
    </div>
  );
}
