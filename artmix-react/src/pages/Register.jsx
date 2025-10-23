/**
 * Page d'inscription avec UX magnifique
 */

import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Mail, Lock, User, Sparkles, ArrowRight, Check, X } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import Input from '../components/ui/Input';
import Button from '../components/ui/Button';
import Alert from '../components/ui/Alert';

export default function Register() {
  const navigate = useNavigate();
  const { register, isLoading } = useAuth();

  const [formData, setFormData] = useState({
    email: '',
    username: '',
    password: '',
    confirmPassword: '',
    first_name: '',
    last_name: '',
    role: 'user',
  });

  const [errors, setErrors] = useState({});
  const [passwordStrength, setPasswordStrength] = useState(0);

  // Validation mot de passe
  const validatePassword = (password) => {
    let strength = 0;
    if (password.length >= 8) strength++;
    if (/[a-z]/.test(password) && /[A-Z]/.test(password)) strength++;
    if (/[0-9]/.test(password)) strength++;
    if (/[^a-zA-Z0-9]/.test(password)) strength++;
    setPasswordStrength(strength);
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
    
    if (name === 'password') {
      validatePassword(value);
    }
    
    // Clear error when user types
    if (errors[name]) {
      setErrors((prev) => ({ ...prev, [name]: '' }));
    }
  };

  const validateForm = () => {
    const newErrors = {};

    if (!formData.email) {
      newErrors.email = 'Email requis';
    } else if (!/\S+@\S+\.\S+/.test(formData.email)) {
      newErrors.email = 'Email invalide';
    }

    if (!formData.username) {
      newErrors.username = "Nom d'utilisateur requis";
    } else if (formData.username.length < 3) {
      newErrors.username = 'Minimum 3 caractères';
    }

    if (!formData.password) {
      newErrors.password = 'Mot de passe requis';
    } else if (formData.password.length < 8) {
      newErrors.password = 'Minimum 8 caractères';
    }

    if (formData.password !== formData.confirmPassword) {
      newErrors.confirmPassword = 'Les mots de passe ne correspondent pas';
    }

    if (!formData.first_name) {
      newErrors.first_name = 'Prénom requis';
    }

    if (!formData.last_name) {
      newErrors.last_name = 'Nom requis';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!validateForm()) return;

    try {
      await register(formData);
      navigate('/profile');
    } catch (error) {
      if (error.response?.data) {
        setErrors(error.response.data);
      }
    }
  };

  const passwordStrengthColor = ['bg-red-500', 'bg-orange-500', 'bg-yellow-500', 'bg-green-500'][passwordStrength - 1] || 'bg-gray-300';
  const passwordStrengthText = ['Faible', 'Moyen', 'Fort', 'Très fort'][passwordStrength - 1] || '';

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-purple-900 via-blue-900 to-purple-900 py-12 px-4 sm:px-6 lg:px-8 relative overflow-hidden">
      {/* Animated background blobs */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <motion.div
          animate={{
            scale: [1, 1.2, 1],
            rotate: [0, 90, 0],
          }}
          transition={{ duration: 20, repeat: Infinity }}
          className="absolute -top-1/2 -left-1/2 w-full h-full bg-purple-500/10 rounded-full blur-3xl"
        />
        <motion.div
          animate={{
            scale: [1.2, 1, 1.2],
            rotate: [90, 0, 90],
          }}
          transition={{ duration: 25, repeat: Infinity }}
          className="absolute -bottom-1/2 -right-1/2 w-full h-full bg-blue-500/10 rounded-full blur-3xl"
        />
      </div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
        className="max-w-2xl w-full space-y-8 bg-white/10 backdrop-blur-xl p-10 rounded-3xl shadow-2xl border border-white/20 relative z-10"
      >
        {/* Header */}
        <div className="text-center">
          <motion.div
            initial={{ scale: 0 }}
            animate={{ scale: 1 }}
            transition={{ type: 'spring', delay: 0.2 }}
            className="mx-auto h-16 w-16 bg-gradient-to-br from-purple-500 to-blue-500 rounded-2xl flex items-center justify-center mb-4"
          >
            <Sparkles className="h-8 w-8 text-white" />
          </motion.div>
          <h2 className="text-4xl font-extrabold text-white mb-2">
            Rejoignez ArtMix
          </h2>
          <p className="text-gray-300">
            Créez votre compte et commencez à générer de l'art IA
          </p>
        </div>

        {/* Form */}
        <form onSubmit={handleSubmit} className="mt-8 space-y-5">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
            <Input
              label="Prénom"
              name="first_name"
              type="text"
              value={formData.first_name}
              onChange={handleChange}
              error={errors.first_name}
              icon={<User className="h-5 w-5" />}
            />

            <Input
              label="Nom"
              name="last_name"
              type="text"
              value={formData.last_name}
              onChange={handleChange}
              error={errors.last_name}
              icon={<User className="h-5 w-5" />}
            />
          </div>

          <Input
            label="Nom d'utilisateur"
            name="username"
            type="text"
            value={formData.username}
            onChange={handleChange}
            error={errors.username}
            icon={<User className="h-5 w-5" />}
            helperText="Minimum 3 caractères"
          />

          <Input
            label="Email"
            name="email"
            type="email"
            value={formData.email}
            onChange={handleChange}
            error={errors.email}
            icon={<Mail className="h-5 w-5" />}
          />

          <div>
            <Input
              label="Mot de passe"
              name="password"
              type="password"
              value={formData.password}
              onChange={handleChange}
              error={errors.password}
              icon={<Lock className="h-5 w-5" />}
            />
            
            {/* Password strength indicator */}
            {formData.password && (
              <motion.div
                initial={{ opacity: 0, height: 0 }}
                animate={{ opacity: 1, height: 'auto' }}
                className="mt-2 space-y-2"
              >
                <div className="flex items-center space-x-2">
                  <div className="flex-1 h-2 bg-gray-700 rounded-full overflow-hidden">
                    <motion.div
                      initial={{ width: 0 }}
                      animate={{ width: `${(passwordStrength / 4) * 100}%` }}
                      className={`h-full ${passwordStrengthColor} transition-all duration-300`}
                    />
                  </div>
                  <span className="text-sm text-gray-300">{passwordStrengthText}</span>
                </div>
                
                <div className="grid grid-cols-2 gap-2 text-xs">
                  <div className={`flex items-center space-x-1 ${formData.password.length >= 8 ? 'text-green-400' : 'text-gray-400'}`}>
                    {formData.password.length >= 8 ? <Check className="h-3 w-3" /> : <X className="h-3 w-3" />}
                    <span>8+ caractères</span>
                  </div>
                  <div className={`flex items-center space-x-1 ${/[0-9]/.test(formData.password) ? 'text-green-400' : 'text-gray-400'}`}>
                    {/[0-9]/.test(formData.password) ? <Check className="h-3 w-3" /> : <X className="h-3 w-3" />}
                    <span>Un chiffre</span>
                  </div>
                  <div className={`flex items-center space-x-1 ${/[a-z]/.test(formData.password) && /[A-Z]/.test(formData.password) ? 'text-green-400' : 'text-gray-400'}`}>
                    {/[a-z]/.test(formData.password) && /[A-Z]/.test(formData.password) ? <Check className="h-3 w-3" /> : <X className="h-3 w-3" />}
                    <span>Majuscule & minuscule</span>
                  </div>
                  <div className={`flex items-center space-x-1 ${/[^a-zA-Z0-9]/.test(formData.password) ? 'text-green-400' : 'text-gray-400'}`}>
                    {/[^a-zA-Z0-9]/.test(formData.password) ? <Check className="h-3 w-3" /> : <X className="h-3 w-3" />}
                    <span>Caractère spécial</span>
                  </div>
                </div>
              </motion.div>
            )}
          </div>

          <Input
            label="Confirmer le mot de passe"
            name="confirmPassword"
            type="password"
            value={formData.confirmPassword}
            onChange={handleChange}
            error={errors.confirmPassword}
            icon={<Lock className="h-5 w-5" />}
          />

          {/* Role selection */}
          <div className="space-y-2">
            <label className="block text-sm font-medium text-gray-300">
              Je suis...
            </label>
            <div className="grid grid-cols-2 gap-3">
              {[
                { value: 'user', label: 'Amateur d\'art', emoji: '🎨' },
                { value: 'artist', label: 'Artiste', emoji: '🖼️' },
              ].map((role) => (
                <motion.button
                  key={role.value}
                  type="button"
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  onClick={() => setFormData((prev) => ({ ...prev, role: role.value }))}
                  className={`p-4 rounded-xl border-2 transition ${
                    formData.role === role.value
                      ? 'border-purple-500 bg-purple-500/20'
                      : 'border-white/20 bg-white/5 hover:bg-white/10'
                  }`}
                >
                  <div className="text-2xl mb-1">{role.emoji}</div>
                  <div className="text-sm font-medium text-white">{role.label}</div>
                </motion.button>
              ))}
            </div>
          </div>

          {/* Global errors */}
          {errors.non_field_errors && (
            <Alert variant="danger">
              {errors.non_field_errors}
            </Alert>
          )}

          {/* Submit button */}
          <Button
            type="submit"
            variant="primary"
            size="lg"
            isLoading={isLoading}
            className="w-full group"
          >
            <span>Créer mon compte</span>
            <ArrowRight className="ml-2 h-5 w-5 group-hover:translate-x-1 transition" />
          </Button>
        </form>

        {/* Footer */}
        <div className="text-center">
          <p className="text-gray-300">
            Vous avez déjà un compte ?{' '}
            <Link
              to="/login"
              className="font-medium text-purple-400 hover:text-purple-300 transition"
            >
              Se connecter
            </Link>
          </p>
        </div>
      </motion.div>
    </div>
  );
}
