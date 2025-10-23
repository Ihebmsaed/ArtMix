/**
 * Page d'accueil ArtMix
 */

import { Link } from 'react-router-dom';
import { Sparkles, Image, Palette, TrendingUp } from 'lucide-react';
import { motion } from 'framer-motion';

export default function Home() {
  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="relative bg-gradient-to-br from-purple-900 via-blue-900 to-indigo-900 text-white py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8 }}
            className="text-center"
          >
            <h1 className="text-5xl md:text-7xl font-bold mb-6">
              Créez de l'<span className="text-purple-300">Art Unique</span>
              <br />
              avec l'IA
            </h1>
            <p className="text-xl md:text-2xl mb-8 text-gray-300 max-w-3xl mx-auto">
              Générez des œuvres d'art extraordinaires en quelques clics grâce à notre intelligence artificielle
            </p>
            <div className="flex justify-center space-x-4">
              <Link
                to="/generator"
                className="bg-purple-600 hover:bg-purple-700 px-8 py-4 rounded-lg text-lg font-semibold transition flex items-center space-x-2"
              >
                <Sparkles className="h-6 w-6" />
                <span>Commencer à Créer</span>
              </Link>
              <Link
                to="/gallery"
                className="bg-white/10 hover:bg-white/20 px-8 py-4 rounded-lg text-lg font-semibold transition flex items-center space-x-2"
              >
                <Image className="h-6 w-6" />
                <span>Voir la Galerie</span>
              </Link>
            </div>
          </motion.div>
        </div>

        {/* Animated gradient background */}
        <div className="absolute inset-0 overflow-hidden pointer-events-none">
          <div className="absolute -top-1/2 -right-1/4 w-96 h-96 bg-purple-500 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-pulse-slow"></div>
          <div className="absolute -bottom-1/2 -left-1/4 w-96 h-96 bg-blue-500 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-pulse-slow" style={{ animationDelay: '2s' }}></div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 bg-white dark:bg-gray-900">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            className="text-center mb-16"
          >
            <h2 className="text-4xl font-bold text-gray-900 dark:text-white mb-4">
              Fonctionnalités Principales
            </h2>
            <p className="text-xl text-gray-600 dark:text-gray-300">
              Tout ce dont vous avez besoin pour créer de l'art numérique
            </p>
          </motion.div>

          <div className="grid md:grid-cols-3 gap-8">
            <FeatureCard
              icon={<Sparkles className="h-12 w-12 text-purple-600" />}
              title="Génération IA"
              description="Créez des œuvres uniques avec 8 styles artistiques différents alimentés par l'IA"
            />
            <FeatureCard
              icon={<Palette className="h-12 w-12 text-blue-600" />}
              title="Personnalisation"
              description="Modifiez les couleurs, l'humeur et la complexité en temps réel"
            />
            <FeatureCard
              icon={<TrendingUp className="h-12 w-12 text-indigo-600" />}
              title="Recommandations"
              description="Recevez des suggestions personnalisées basées sur vos créations"
            />
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="bg-gradient-to-r from-purple-600 to-blue-600 py-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h2 className="text-3xl md:text-4xl font-bold text-white mb-6">
            Prêt à créer votre chef-d'œuvre ?
          </h2>
          <Link
            to="/register"
            className="inline-block bg-white text-purple-600 hover:bg-gray-100 px-8 py-4 rounded-lg text-lg font-semibold transition"
          >
            Commencer Gratuitement
          </Link>
        </div>
      </section>
    </div>
  );
}

function FeatureCard({ icon, title, description }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      whileInView={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.6 }}
      className="bg-gray-50 dark:bg-gray-800 p-8 rounded-xl hover:shadow-xl transition"
    >
      <div className="mb-4">{icon}</div>
      <h3 className="text-2xl font-bold text-gray-900 dark:text-white mb-3">
        {title}
      </h3>
      <p className="text-gray-600 dark:text-gray-300">
        {description}
      </p>
    </motion.div>
  );
}
