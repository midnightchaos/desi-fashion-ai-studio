import { ImageWithFallback } from './figma/ImageWithFallback';
import { Target, Users, Zap, Heart } from 'lucide-react';
import { BackgroundWrapper } from './BackgroundWrapper';

export function AboutPage() {
  return (
    <BackgroundWrapper>
      <main className="max-w-7xl mx-auto px-8 py-16">
        {/* Hero Section */}
        <div className="text-center mb-20">
          <h1 className="text-6xl mb-6 text-gray-900">
            Transforming Fashion Design with AI
          </h1>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            We're on a mission to democratize fashion design and empower creators 
            worldwide with cutting-edge AI technology
          </p>
        </div>

        {/* Mission Section */}
        <div className="grid grid-cols-2 gap-16 items-center mb-32">
          <div className="relative h-[500px] rounded-3xl overflow-hidden shadow-2xl">
            <ImageWithFallback
              src="https://images.unsplash.com/photo-1742440710226-450e3b85c100?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxjcmVhdGl2ZSUyMHdvcmtzcGFjZSUyMGRlc2lnbnxlbnwxfHx8fDE3NjUwNDcwMzV8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral"
              alt="Creative workspace"
              className="w-full h-full object-cover"
            />
          </div>
          <div className="space-y-6">
            <div className="inline-flex items-center gap-3 bg-purple-100 px-4 py-2 rounded-full">
              <Target className="w-5 h-5 text-purple-600" />
              <span className="text-purple-900">Our Mission</span>
            </div>
            <h2 className="text-5xl text-gray-900">
              Empowering Creative Expression
            </h2>
            <p className="text-xl text-gray-600 leading-relaxed">
              At desimorph, we believe that everyone deserves access to professional-grade 
              design tools. Our AI-powered platform breaks down the barriers between imagination 
              and creation, allowing designers of all skill levels to bring their fashion visions to life.
            </p>
            <p className="text-xl text-gray-600 leading-relaxed">
              Whether you're a seasoned professional or just starting your creative journey, 
              desimorph provides the tools you need to transform sketches into stunning designs, 
              generate unique creations from text, and customize every detail to perfection.
            </p>
          </div>
        </div>

        {/* Values Section */}
        <div className="mb-32">
          <h2 className="text-5xl text-gray-900 text-center mb-16">Our Core Values</h2>
          <div className="grid grid-cols-3 gap-8">
            {/* Innovation */}
            <div className="bg-gradient-to-br from-purple-50 to-pink-50 p-8 rounded-2xl">
              <div className="bg-white w-16 h-16 rounded-xl flex items-center justify-center mb-6">
                <Zap className="w-8 h-8 text-purple-600" />
              </div>
              <h3 className="text-2xl mb-4 text-gray-900">Innovation</h3>
              <p className="text-gray-600 leading-relaxed">
                We constantly push the boundaries of what's possible with AI technology, 
                bringing the latest advancements to fashion designers worldwide.
              </p>
            </div>

            {/* Accessibility */}
            <div className="bg-gradient-to-br from-blue-50 to-cyan-50 p-8 rounded-2xl">
              <div className="bg-white w-16 h-16 rounded-xl flex items-center justify-center mb-6">
                <Users className="w-8 h-8 text-blue-600" />
              </div>
              <h3 className="text-2xl mb-4 text-gray-900">Accessibility</h3>
              <p className="text-gray-600 leading-relaxed">
                Design tools shouldn't be exclusive. We make professional-grade fashion 
                design accessible to creators everywhere, regardless of their background.
              </p>
            </div>

            {/* Creativity */}
            <div className="bg-gradient-to-br from-pink-50 to-rose-50 p-8 rounded-2xl">
              <div className="bg-white w-16 h-16 rounded-xl flex items-center justify-center mb-6">
                <Heart className="w-8 h-8 text-pink-600" />
              </div>
              <h3 className="text-2xl mb-4 text-gray-900">Creativity</h3>
              <p className="text-gray-600 leading-relaxed">
                Your creativity is limitless, and so are our tools. We provide the canvas 
                for your imagination, without constraints or compromises.
              </p>
            </div>
          </div>
        </div>

        {/* Team Section */}
        <div className="grid grid-cols-2 gap-16 items-center mb-32">
          <div className="space-y-6">
            <div className="inline-flex items-center gap-3 bg-pink-100 px-4 py-2 rounded-full">
              <Users className="w-5 h-5 text-pink-600" />
              <span className="text-pink-900">Our Team</span>
            </div>
            <h2 className="text-5xl text-gray-900">
              Built by Designers, for Designers
            </h2>
            <p className="text-xl text-gray-600 leading-relaxed">
              Our team brings together fashion designers, AI researchers, and technology 
              innovators from around the world. We understand the challenges of the design 
              process because we've lived them ourselves.
            </p>
            <p className="text-xl text-gray-600 leading-relaxed">
              This unique blend of fashion expertise and cutting-edge technology allows us 
              to create tools that truly understand and enhance the creative process.
            </p>
          </div>
          <div className="relative h-[500px] rounded-3xl overflow-hidden shadow-2xl">
            <ImageWithFallback
              src="https://images.unsplash.com/photo-1730342754580-a9b32e0975a9?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxmYXNoaW9uJTIwZGVzaWduZXIlMjB0ZWFtfGVufDF8fHx8MTc2NTE3MzQ5Mnww&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral"
              alt="Design team"
              className="w-full h-full object-cover"
            />
          </div>
        </div>

        {/* Stats Section */}
        <div className="bg-gradient-to-r from-purple-600 to-pink-600 rounded-3xl px-12 py-20 mb-32">
          <div className="grid grid-cols-3 gap-12 text-center text-white">
            <div>
              <div className="text-6xl mb-4">10K+</div>
              <div className="text-xl text-purple-100">Active Designers</div>
            </div>
            <div>
              <div className="text-6xl mb-4">500K+</div>
              <div className="text-xl text-purple-100">Designs Created</div>
            </div>
            <div>
              <div className="text-6xl mb-4">150+</div>
              <div className="text-xl text-purple-100">Countries Reached</div>
            </div>
          </div>
        </div>

        {/* Vision Section */}
        <div className="text-center max-w-4xl mx-auto">
          <h2 className="text-5xl mb-6 text-gray-900">The Future of Fashion Design</h2>
          <p className="text-xl text-gray-600 leading-relaxed mb-8">
            We envision a world where every creative individual has the power to design 
            professional-quality fashion without barriers. Through continuous innovation 
            and community feedback, we're building the future of fashion design, one AI-powered 
            tool at a time.
          </p>
          <p className="text-xl text-gray-600 leading-relaxed">
            Join us on this exciting journey and be part of the fashion design revolution.
          </p>
        </div>
      </main>
    </BackgroundWrapper>
  );
}