import { ImageWithFallback } from './figma/ImageWithFallback';
import { Sparkles, Wand2, Sliders } from 'lucide-react';
import { BackgroundWrapper } from './BackgroundWrapper';

interface HomePageProps {
  onNavigate: (page: 'home' | 'login') => void;
}

export function HomePage({ onNavigate }: HomePageProps) {
  return (
    <BackgroundWrapper>
      <main className="max-w-7xl mx-auto px-8 py-16">
        {/* Hero Section */}
        <div className="text-center mb-20">
          <h1 className="text-6xl mb-4 text-gray-900">
            Transform Your Fashion Ideas
          </h1>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            Bring your creative vision to life with AI-powered design tools
          </p>
        </div>

        {/* Feature Sections */}
        <div className="space-y-32">
          {/* Feature 1: Hand Sketches */}
          <div className="grid grid-cols-2 gap-16 items-center">
            <div className="space-y-6">
              <div className="inline-flex items-center gap-3 bg-purple-100 px-4 py-2 rounded-full">
                <Sparkles className="w-5 h-5 text-purple-600" />
                <span className="text-purple-900">Sketch to Design</span>
              </div>
              <h2 className="text-5xl text-gray-900">
                Generate Through Hand Sketches
              </h2>
              <p className="text-xl text-gray-600 leading-relaxed">
                Transform your hand-drawn fashion sketches into stunning digital designs. 
                Simply upload your drawings and watch as our AI brings them to life with 
                realistic textures, colors, and details.
              </p>
              <button 
                onClick={() => onNavigate('login')}
                className="bg-gray-900 text-white px-8 py-4 rounded-full hover:bg-gray-800 transition-colors inline-flex items-center gap-2"
              >
                Get Started
                <span>&rarr;</span>
              </button>
            </div>
            <div className="relative h-[500px] rounded-3xl overflow-hidden shadow-2xl">
              <ImageWithFallback
                src="https://images.unsplash.com/photo-1712685884939-c0969ab2e758?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxmYXNoaW9uJTIwc2tldGNoJTIwaGFuZCUyMGRyYXdpbmd8ZW58MXx8fHwxNzY1MTcyMzEyfDA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral"
                alt="Fashion hand sketch"
                className="w-full h-full object-cover"
              />
            </div>
          </div>

          {/* Feature 2: Prompt Generation */}
          <div className="grid grid-cols-2 gap-16 items-center">
            <div className="relative h-[500px] rounded-3xl overflow-hidden shadow-2xl">
              <ImageWithFallback
                src="https://images.unsplash.com/photo-1564518160120-94178fcdf5d4?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxBSSUyMGdlbmVyYXRpdmUlMjBmYXNoaW9uJTIwZGVzaWdufGVufDF8fHx8MTc2NTE3MjMxMnww&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral"
                alt="AI generated fashion"
                className="w-full h-full object-cover"
              />
            </div>
            <div className="space-y-6">
              <div className="inline-flex items-center gap-3 bg-pink-100 px-4 py-2 rounded-full">
                <Wand2 className="w-5 h-5 text-pink-600" />
                <span className="text-pink-900">AI Generation</span>
              </div>
              <h2 className="text-5xl text-gray-900">
                Generate Image Through Prompt
              </h2>
              <p className="text-xl text-gray-600 leading-relaxed">
                Describe your vision in words and let our advanced AI create unique fashion 
                designs. From elegant evening gowns to streetwear, generate limitless design 
                variations with simple text prompts.
              </p>
              <button 
                onClick={() => onNavigate('login')}
                className="bg-gray-900 text-white px-8 py-4 rounded-full hover:bg-gray-800 transition-colors inline-flex items-center gap-2"
              >
                Try It Now
                <span>&rarr;</span>
              </button>
            </div>
          </div>

          {/* Feature 3: Customization */}
          <div className="grid grid-cols-2 gap-16 items-center">
            <div className="space-y-6">
              <div className="inline-flex items-center gap-3 bg-blue-100 px-4 py-2 rounded-full">
                <Sliders className="w-5 h-5 text-blue-600" />
                <span className="text-blue-900">Fine Tuning</span>
              </div>
              <h2 className="text-5xl text-gray-900">
                Customization
              </h2>
              <p className="text-xl text-gray-600 leading-relaxed">
                Perfect every detail with powerful customization tools. Adjust colors, 
                patterns, fabrics, and silhouettes. Fine-tune your designs until they 
                match your exact vision with precision editing controls.
              </p>
              <button 
                onClick={() => onNavigate('login')}
                className="bg-gray-900 text-white px-8 py-4 rounded-full hover:bg-gray-800 transition-colors inline-flex items-center gap-2"
              >
                Start Customizing
                <span>&rarr;</span>
              </button>
            </div>
            <div className="relative h-[500px] rounded-3xl overflow-hidden shadow-2xl">
              <ImageWithFallback
                src="https://images.unsplash.com/photo-1764298493253-e49696c110e7?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxmYXNoaW9uJTIwY3VzdG9taXphdGlvbiUyMHRhaWxvcmluZ3xlbnwxfHx8fDE3NjUxNzIzMTJ8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral"
                alt="Fashion customization"
                className="w-full h-full object-cover"
              />
            </div>
          </div>
        </div>

        {/* CTA Section */}
        <div className="text-center mt-32 bg-gradient-to-r from-purple-600 to-pink-600 rounded-3xl px-12 py-20">
          <h2 className="text-5xl text-white mb-6">
            Ready to Transform Your Designs?
          </h2>
          <p className="text-xl text-purple-100 mb-8 max-w-2xl mx-auto">
            Join thousands of fashion designers already creating stunning designs with desimorph
          </p>
          <button 
            onClick={() => onNavigate('login')}
            className="bg-white text-purple-600 px-10 py-4 rounded-full hover:bg-gray-100 transition-colors"
          >
            Get Started Free
          </button>
        </div>
      </main>
    </BackgroundWrapper>
  );
}