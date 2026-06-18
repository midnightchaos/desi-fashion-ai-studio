import React, { useState, useRef } from 'react';
import { Home, Compass, Plus, MessageCircle, Settings, User, Bell, Upload, Wand2, Sparkles, Sliders, Download, Save, Share2, Heart, LogOut, Search, ExternalLink, Maximize, X } from 'lucide-react';

const Desimorph = () => {
  const [currentPage, setCurrentPage] = useState('welcome');
  const [user, setUser] = useState<{ name: string; email: string } | null>(null);
  const [activeTab, setActiveTab] = useState('home');
  const [selectedImage, setSelectedImage] = useState<string | null>(null);
  const [prompt, setPrompt] = useState('');
  const [generatedImages, setGeneratedImages] = useState<string[]>([]);
  const [loading, setLoading] = useState(false);
  const [savedDesigns, setSavedDesigns] = useState<Array<{ id: number; image: string; title?: string }>>([]);
  const [vtonModelImage, setVtonModelImage] = useState<string | null>(null);
  const [vtonGarmentImage, setVtonGarmentImage] = useState<string | null>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);
  const garmentInputRef = useRef<HTMLInputElement>(null);
  const modelInputRef = useRef<HTMLInputElement>(null);
  const [modelImage, setModelImage] = useState<string | null>(null);
  const [garmentImage, setGarmentImage] = useState<string | null>(null);
  const [vtonLoading, setVtonLoading] = useState(false);
  const [vtonResult, setVtonResult] = useState<string | null>(null);
  const [fullScreenImage, setFullScreenImage] = useState<string | null>(null);

  const fashionFeed = [
    { id: 1, image: 'https://images.unsplash.com/photo-1691689761290-2641cf0fc59a', title: 'Streetwear Collection', likes: 234 },
    { id: 2, image: 'https://images.unsplash.com/photo-1760083545495-b297b1690672', title: 'Elegant Evening', likes: 456 },
    { id: 3, image: 'https://images.unsplash.com/photo-1616877097220-04cecf987924', title: 'Summer Vibes', likes: 189 },
    { id: 4, image: 'https://images.unsplash.com/photo-1706908431582-df12b1815d50', title: 'Winter Style', likes: 321 },
    { id: 5, image: 'https://images.unsplash.com/photo-1538329972958-465d6d2144ed', title: 'Urban Fashion', likes: 278 },
    { id: 6, image: 'https://images.unsplash.com/photo-1763336016192-c7b62602e993', title: 'Haute Couture', likes: 512 },
  ];

  // Function to download image
  const handleDownload = (imageUrl: string | null) => {
    if (!imageUrl) return;
    
    // Create a temporary link element
    const link = document.createElement('a');
    link.href = imageUrl;
    link.download = `desimorph-design-${Date.now()}.png`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  // Function to launch Python app
  const launchPythonStudio = () => {
    // Call backend API to launch the Python application
    fetch('http://localhost:5000/api/launch-studio', {
      method: 'POST',
    })
      .then(response => response.json())
      .then(data => {
        console.log('Python studio launched:', data);
      })
      .catch(error => {
        console.error('Error launching studio:', error);
        alert('Please make sure the backend server is running!\n\nRun: python api_server.py');
      });
  };

  // Welcome/Login Page
  const WelcomePage = () => {
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [name, setName] = useState('');
    const [isLogin, setIsLogin] = useState(true);

    const handleSubmit = () => {
      if (email && password && (!isLogin ? name : true)) {
        setUser({ name: name || 'Designer', email });
        setCurrentPage('onboarding');
      }
    };

    return (
      <div className="min-h-screen bg-gradient-to-br from-purple-50 via-white to-pink-50 flex items-center justify-center p-4">
        <div className="max-w-md w-full bg-white rounded-3xl shadow-2xl p-8">
          <div className="text-center mb-8">
            <div className="w-16 h-16 bg-gradient-to-br from-purple-600 to-pink-600 rounded-full mx-auto mb-4 flex items-center justify-center">
              <Sparkles className="w-8 h-8 text-white" />
            </div>
            <h1 className="text-3xl font-bold text-gray-900 mb-2">Desimorph</h1>
            <p className="text-gray-600">Transform your fashion ideas with AI</p>
          </div>

          <div className="space-y-4">
            {!isLogin && (
              <input
                type="text"
                placeholder="Full Name"
                value={name}
                onChange={(e) => setName(e.target.value)}
                className="w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:outline-none focus:border-purple-600"
              />
            )}
            <input
              type="email"
              placeholder="Email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:outline-none focus:border-purple-600"
            />
            <input
              type="password"
              placeholder="Password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:outline-none focus:border-purple-600"
            />
            <button
              onClick={handleSubmit}
              className="w-full py-3 bg-gradient-to-r from-purple-600 to-pink-600 text-white rounded-xl hover:opacity-90 transition"
            >
              {isLogin ? 'Sign In' : 'Create Account'}
            </button>
          </div>

          <div className="mt-4 text-center">
            <button
              onClick={() => setIsLogin(!isLogin)}
              className="text-purple-600 hover:underline"
            >
              {isLogin ? 'Need an account? Sign up' : 'Already have an account? Sign in'}
            </button>
          </div>
        </div>
      </div>
    );
  };

  // Onboarding Flow
  const OnboardingPage = () => {
    const [step, setStep] = useState(0);
    const [interests, setInterests] = useState<string[]>([]);

    const interestOptions = [
      'Sketch to Design',
      'AI Generation',
      'Customization',
      'Find Inspiration',
      'Showcase Work'
    ];

    const toggleInterest = (interest: string) => {
      setInterests(prev =>
        prev.includes(interest)
          ? prev.filter(i => i !== interest)
          : [...prev, interest]
      );
    };

    return (
      <div className="min-h-screen bg-gradient-to-br from-purple-50 via-white to-pink-50 flex items-center justify-center p-4">
        <div className="max-w-md w-full bg-white rounded-3xl shadow-2xl p-8">
          <div className="mb-8">
            <div className="flex gap-2 mb-6">
              {[0, 1].map((i) => (
                <div
                  key={i}
                  className={`h-1 flex-1 rounded-full ${i <= step ? 'bg-purple-600' : 'bg-gray-300'}`}
                />
              ))}
            </div>

            {step === 0 && (
              <>
                <h2 className="text-3xl font-bold text-gray-900 mb-4">
                  Welcome to Desimorph!
                </h2>
                <p className="text-gray-600 mb-6">
                  Let's personalize your experience
                </p>
                <button
                  onClick={() => setStep(1)}
                  className="w-full py-3 bg-purple-600 text-white rounded-xl hover:bg-purple-700"
                >
                  Get Started
                </button>
              </>
            )}

            {step === 1 && (
              <>
                <h2 className="text-3xl font-bold text-gray-900 mb-4">
                  What interests you?
                </h2>
                <p className="text-gray-600 mb-6">Select all that apply</p>
                <div className="space-y-3 mb-6">
                  {interestOptions.map((interest) => (
                    <button
                      key={interest}
                      onClick={() => toggleInterest(interest)}
                      className={`w-full py-3 rounded-xl border-2 transition ${interests.includes(interest)
                          ? 'border-purple-600 bg-purple-50'
                          : 'border-gray-300 hover:border-gray-400'
                        }`}
                    >
                      {interest}
                    </button>
                  ))}
                </div>
                <button
                  onClick={() => setCurrentPage('dashboard')}
                  disabled={interests.length === 0}
                  className={`w-full py-3 rounded-xl ${interests.length > 0
                      ? 'bg-purple-600 text-white hover:bg-purple-700'
                      : 'bg-gray-300 text-gray-500 cursor-not-allowed'
                    }`}
                >
                  Continue to Dashboard
                </button>
              </>
            )}
          </div>
        </div>
      </div>
    );
  };

  // Home Feed
  const HomeFeed = () => {
    return (
      <div className="h-full overflow-y-auto p-6">
        <div className="max-w-7xl mx-auto">
          <h2 className="text-3xl font-bold text-gray-900 mb-6">Your Feed</h2>
          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
            {fashionFeed.map((item) => (
              <div
                key={item.id}
                className="group cursor-pointer bg-white rounded-2xl overflow-hidden shadow-sm hover:shadow-xl transition"
              >
                <div className="relative aspect-[3/4]">
                  <img
                    src={item.image}
                    alt={item.title}
                    className="w-full h-full object-cover"
                  />
                  <div className="absolute inset-0 bg-black bg-opacity-0 group-hover:bg-opacity-20 transition" />
                  <button
                    onClick={() => {
                      setSavedDesigns(prev => [...prev, item]);
                    }}
                    className="absolute top-3 right-3 w-10 h-10 bg-white rounded-full flex items-center justify-center opacity-0 group-hover:opacity-100 transition"
                  >
                    <Heart className="w-5 h-5 text-red-500" />
                  </button>
                </div>
                <div className="p-3">
                  <h3 className="font-medium text-gray-900 mb-1">{item.title}</h3>
                  <div className="flex items-center gap-1 text-sm text-gray-600">
                    <Heart className="w-4 h-4" />
                    <span>{item.likes}</span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    );
  };

  // Explore Page
  const ExplorePage = () => {
    const [searchQuery, setSearchQuery] = useState('');
    const categories = ['Trending', 'Haute Couture', 'Streetwear', 'Sustainable', 'Vintage'];

    return (
      <div className="h-full overflow-y-auto">
        <div className="bg-white border-b border-gray-200 p-6">
          <div className="max-w-2xl mx-auto">
            <div className="relative">
              <Search className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" />
              <input
                type="text"
                placeholder="Search designs, designers..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="w-full pl-12 pr-4 py-3 bg-gray-100 rounded-full focus:outline-none focus:ring-2 focus:ring-purple-500"
              />
            </div>
          </div>
        </div>

        <div className="bg-gradient-to-r from-purple-50 to-pink-50 p-8">
          <h2 className="text-3xl font-bold text-gray-900 mb-4">Explore Designs</h2>
          <p className="text-gray-600">Discover trending fashion from our community</p>
        </div>

        <div className="p-6">
          <div className="flex gap-3 mb-6 overflow-x-auto pb-2">
            {categories.map((cat) => (
              <button
                key={cat}
                className="px-6 py-2 bg-gray-100 hover:bg-gray-200 rounded-full whitespace-nowrap"
              >
                {cat}
              </button>
            ))}
          </div>

          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
            {fashionFeed.map((item) => (
              <div key={item.id} className="bg-white rounded-2xl overflow-hidden shadow-sm hover:shadow-xl transition">
                <img src={item.image} alt={item.title} className="w-full aspect-[3/4] object-cover" />
                <div className="p-3">
                  <h3 className="font-medium text-gray-900">{item.title}</h3>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    );
  };

  // Create Page with Python Studio Launch
  const CreatePage = () => {
    const [activeMode, setActiveMode] = useState('prompt');

    const handleSketchUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
      const file = e.target.files?.[0];
      if (file) {
        const reader = new FileReader();
        reader.onload = (event) => {
          setSelectedImage(event.target?.result as string);
        };
        reader.readAsDataURL(file);
      }
    };

    const handleGenerate = () => {
      setLoading(true);
      setTimeout(() => {
        setGeneratedImages([
          'https://images.unsplash.com/photo-1691689761290-2641cf0fc59a',
          'https://images.unsplash.com/photo-1760083545495-b297b1690672'
        ]);
        setLoading(false);
      }, 2000);
    };

    const handleVtonGenerate = async () => {
      if (!modelImage || !garmentImage) return;
      
      setVtonLoading(true);
      try {
        const response = await fetch('http://localhost:5000/api/vton', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({
            model_image: modelImage,
            garment_image: garmentImage,
          }),
        });
        
        const data = await response.json();
        if (data.success) {
          setVtonResult(data.image);
        } else {
          alert('Error: ' + data.error);
        }
      } catch (error) {
        console.error('VTON error:', error);
        alert('Failed to connect to VTON API');
      } finally {
        setVtonLoading(false);
      }
    };

    const handleVTON = async () => {
      if (!vtonModelImage || !vtonGarmentImage) return;
      
      setLoading(true);
      try {
        const response = await fetch('http://localhost:5000/api/vton', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            model_image: vtonModelImage,
            garment_image: vtonGarmentImage
          })
        });
        
        const data = await response.json();
        if (data.success) {
          setGeneratedImages([data.image]);
        } else {
          alert(`Error: ${data.error}`);
        }
      } catch (error) {
        console.error('VTON Error:', error);
        alert('Failed to connect to backend server');
      } finally {
        setLoading(false);
      }
    };

    return (
      <div className="h-full overflow-y-auto p-6">
        <div className="max-w-6xl mx-auto">
          <h1 className="text-4xl font-bold text-gray-900 mb-8">Create Your Design</h1>

          <div className="flex gap-4 mb-8">
            {[
              { key: 'prompt', icon: Wand2, label: 'Text Prompt' },
              { key: 'sketch', icon: Upload, label: 'Sketch Upload' },
              { key: 'vton', icon: Sparkles, label: 'Virtual Try-On' },
              { key: 'customize', icon: Sliders, label: 'Full Studio' }
            ].map(({ key, icon: Icon, label }) => (
              <button
                key={key}
                onClick={() => {
                  if (key === 'customize') {
                    launchPythonStudio();
                  } else {
                    setActiveMode(key);
                  }
                }}
                className={`flex items-center gap-2 px-6 py-3 rounded-xl transition ${activeMode === key && key !== 'customize'
                    ? 'bg-purple-600 text-white'
                    : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                  }`}
              >
                <Icon className="w-5 h-5" />
                {label}
                {key === 'customize' && <ExternalLink className="w-4 h-4 ml-1" />}
              </button>
            ))}
          </div>

          <div className="grid grid-cols-2 gap-8">
            <div className="bg-white rounded-2xl p-6 shadow-lg">
              {activeMode === 'prompt' && (
                <>
                  <h3 className="text-xl font-bold mb-4">Describe Your Design</h3>
                  <textarea
                    value={prompt}
                    onChange={(e) => setPrompt(e.target.value)}
                    placeholder="E.g., A flowing summer dress with floral patterns, elegant evening gown with sequins..."
                    className="w-full h-48 p-4 border-2 border-gray-300 rounded-xl focus:outline-none focus:border-purple-600 resize-none"
                  />
                  <button
                    onClick={handleGenerate}
                    disabled={!prompt || loading}
                    className={`w-full mt-4 py-3 rounded-xl transition ${prompt && !loading
                        ? 'bg-purple-600 text-white hover:bg-purple-700'
                        : 'bg-gray-300 text-gray-500 cursor-not-allowed'
                      }`}
                  >
                    {loading ? 'Generating...' : 'Generate Design'}
                  </button>
                </>
              )}

              {activeMode === 'sketch' && (
                <>
                  <h3 className="text-xl font-bold mb-4">Upload Your Sketch</h3>
                  <button
                    onClick={handleGenerate}
                    disabled={!selectedImage || loading}
                    className={`w-full mt-4 py-3 rounded-xl transition ${selectedImage && !loading
                        ? 'bg-purple-600 text-white hover:bg-purple-700'
                        : 'bg-gray-300 text-gray-500 cursor-not-allowed'
                      }`}
                  >
                    {loading ? 'Processing...' : 'Transform Sketch'}
                  </button>
                </>
              )}

              {activeMode === 'vton' && (
                <div className="space-y-6">
                  <h3 className="text-xl font-bold mb-4">Virtual Try-On</h3>
                  
                  <div className="grid grid-cols-2 gap-4">
                    <div className="space-y-2">
                       <p className="text-sm font-medium text-gray-600">1. Person Image</p>
                       <div 
                        onClick={() => modelInputRef.current?.click()}
                        className="aspect-square border-2 border-dashed border-gray-300 rounded-xl flex flex-col items-center justify-center cursor-pointer hover:border-purple-600 bg-gray-50 overflow-hidden"
                       >
                         {modelImage ? (
                           <img src={modelImage} className="w-full h-full object-cover" />
                         ) : (
                           <Upload className="w-8 h-8 text-gray-400" />
                         )}
                       </div>
                       <input ref={modelInputRef} type="file" hidden onChange={(e) => {
                         const file = e.target.files?.[0];
                         if (file) {
                           const reader = new FileReader();
                           reader.onload = (ev) => setModelImage(ev.target?.result as string);
                           reader.readAsDataURL(file);
                         }
                       }} />
                    </div>

                    <div className="space-y-2">
                       <p className="text-sm font-medium text-gray-600">2. Garment Image</p>
                       <div 
                        onClick={() => garmentInputRef.current?.click()}
                        className="aspect-square border-2 border-dashed border-gray-300 rounded-xl flex flex-col items-center justify-center cursor-pointer hover:border-purple-600 bg-gray-50 overflow-hidden"
                       >
                         {garmentImage ? (
                           <img src={garmentImage} className="w-full h-full object-cover" />
                         ) : (
                           <Upload className="w-8 h-8 text-gray-400" />
                         )}
                       </div>
                       <input ref={garmentInputRef} type="file" hidden onChange={(e) => {
                         const file = e.target.files?.[0];
                         if (file) {
                           const reader = new FileReader();
                           reader.onload = (ev) => setGarmentImage(ev.target?.result as string);
                           reader.readAsDataURL(file);
                         }
                       }} />
                    </div>
                  </div>

                  <button
                    onClick={handleVtonGenerate}
                    disabled={!modelImage || !garmentImage || vtonLoading}
                    className={`w-full py-4 rounded-xl font-bold text-lg transition ${modelImage && garmentImage && !vtonLoading
                        ? 'bg-gradient-to-r from-purple-600 to-pink-600 text-white shadow-lg'
                        : 'bg-gray-300 text-gray-500 cursor-not-allowed'
                      }`}
                  >
                    {vtonLoading ? '🪄 Processing Try-On...' : '✨ Try It On!'}
                  </button>
                </div>
              )}

              {activeMode === 'vton' && (
                <div className="space-y-6">
                  <h3 className="text-xl font-bold mb-4">Virtual Try-On</h3>
                  
                  <div className="grid grid-cols-2 gap-4">
                    <div 
                      onClick={() => fileInputRef.current?.click()}
                      className="border-2 border-dashed border-gray-300 rounded-xl p-4 text-center cursor-pointer hover:border-purple-600 transition"
                    >
                      {vtonModelImage ? (
                        <img src={vtonModelImage} alt="Model" className="h-40 mx-auto rounded-lg object-cover" />
                      ) : (
                        <div className="py-8">
                          <User className="w-8 h-8 text-gray-400 mx-auto mb-2" />
                          <p className="text-sm text-gray-600 font-medium">Model / Person</p>
                        </div>
                      )}
                    </div>
                    
                    <div 
                      onClick={() => garmentInputRef.current?.click()}
                      className="border-2 border-dashed border-gray-300 rounded-xl p-4 text-center cursor-pointer hover:border-purple-600 transition"
                    >
                      {vtonGarmentImage ? (
                        <img src={vtonGarmentImage} alt="Garment" className="h-40 mx-auto rounded-lg object-cover" />
                      ) : (
                        <div className="py-8">
                          <Plus className="w-8 h-8 text-gray-400 mx-auto mb-2" />
                          <p className="text-sm text-gray-600 font-medium">Garment / Cloth</p>
                        </div>
                      )}
                    </div>
                  </div>

                  <input
                    ref={fileInputRef}
                    type="file"
                    accept="image/*"
                    onChange={(e) => {
                      const file = e.target.files?.[0];
                      if (file) {
                        const reader = new FileReader();
                        reader.onload = (ev) => setVtonModelImage(ev.target?.result as string);
                        reader.readAsDataURL(file);
                      }
                    }}
                    className="hidden"
                  />
                  
                  <input
                    ref={garmentInputRef}
                    type="file"
                    accept="image/*"
                    onChange={(e) => {
                      const file = e.target.files?.[0];
                      if (file) {
                        const reader = new FileReader();
                        reader.onload = (ev) => setVtonGarmentImage(ev.target?.result as string);
                        reader.readAsDataURL(file);
                      }
                    }}
                    className="hidden"
                  />

                  <button
                    onClick={handleVTON}
                    disabled={!vtonModelImage || !vtonGarmentImage || loading}
                    className={`w-full py-3 rounded-xl transition ${vtonModelImage && vtonGarmentImage && !loading
                        ? 'bg-purple-600 text-white hover:bg-purple-700'
                        : 'bg-gray-300 text-gray-500 cursor-not-allowed'
                      }`}
                  >
                    {loading ? 'Virtual Fitting...' : '✨ Try It On'}
                  </button>
                </div>
              )}
            </div>

            <div className="bg-white rounded-2xl p-6 shadow-lg">
              <h3 className="text-xl font-bold mb-4">Generated Design</h3>
              {loading || vtonLoading ? (
                <div className="flex items-center justify-center h-96">
                  <div className="animate-spin rounded-full h-16 w-16 border-4 border-purple-600 border-t-transparent"></div>
                  <p className="ml-4 text-purple-600 font-medium">Magic is happening...</p>
                </div>
              ) : (activeMode === 'vton' ? (vtonResult ? (
                <div className="space-y-4">
                  <div className="relative group">
                    <img src={vtonResult} alt="VTON Result" className="w-full rounded-xl shadow-2xl" />
                    <div className="absolute top-2 right-2 flex gap-2 opacity-0 group-hover:opacity-100 transition">
                      <button 
                        onClick={() => setFullScreenImage(vtonResult)}
                        className="p-2 bg-white rounded-full shadow hover:bg-gray-100"
                      >
                        <Maximize className="w-5 h-5 text-gray-700" />
                      </button>
                      <button 
                        onClick={() => handleDownload(vtonResult)}
                        className="p-2 bg-white rounded-full shadow hover:bg-gray-100"
                      >
                        <Download className="w-5 h-5 text-gray-700" />
                      </button>
                      <button
                        onClick={() => setSavedDesigns(prev => [...prev, { id: Date.now(), image: vtonResult }])}
                        className="p-2 bg-white rounded-full shadow hover:bg-gray-100"
                      >
                        <Save className="w-5 h-5 text-gray-700" />
                      </button>
                    </div>
                  </div>
                </div>
              ) : (
                <div className="flex flex-col items-center justify-center h-96 text-gray-400 text-center">
                  <Sparkles className="w-16 h-16 mb-4" />
                  <p>Upload your images and click "Try It On"<br/>to see the magic!</p>
                </div>
              )) : generatedImages.length > 0 ? (
                <div className="space-y-4">
                  {generatedImages.map((img, idx) => (
                    <div key={idx} className="relative group">
                      <img src={img} alt={`Generated ${idx}`} className="w-full rounded-xl" />
                      <div className="absolute top-2 right-2 flex gap-2 opacity-0 group-hover:opacity-100 transition">
                        <button 
                          onClick={() => setFullScreenImage(img)}
                          className="p-2 bg-white rounded-full shadow hover:bg-gray-100"
                        >
                          <Maximize className="w-5 h-5 text-gray-700" />
                        </button>
                        <button 
                          onClick={() => handleDownload(img)}
                          className="p-2 bg-white rounded-full shadow hover:bg-gray-100"
                        >
                          <Download className="w-5 h-5 text-gray-700" />
                        </button>
                        <button
                          onClick={() => setSavedDesigns(prev => [...prev, { id: Date.now(), image: img }])}
                          className="p-2 bg-white rounded-full shadow hover:bg-gray-100"
                        >
                          <Save className="w-5 h-5 text-gray-700" />
                        </button>
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <div className="flex items-center justify-center h-96 text-gray-400">
                  <Sparkles className="w-16 h-16" />
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    );
  };

  // Profile Page
  const ProfilePage = () => {
    return (
      <div className="h-full overflow-y-auto p-6">
        <div className="max-w-2xl mx-auto text-center">
          <div className="w-32 h-32 bg-gradient-to-br from-purple-600 to-pink-600 rounded-full mx-auto mb-6 flex items-center justify-center">
            <User className="w-16 h-16 text-white" />
          </div>
          <h2 className="text-3xl font-bold text-gray-900 mb-2">{user?.name || 'Designer'}</h2>
          <p className="text-gray-600 mb-6">{user?.email}</p>

          <div className="flex justify-center gap-8 mb-8">
            <div className="text-center">
              <div className="text-2xl font-bold text-gray-900">{savedDesigns.length}</div>
              <div className="text-sm text-gray-600">Saved</div>
            </div>
            <div className="text-center">
              <div className="text-2xl font-bold text-gray-900">0</div>
              <div className="text-sm text-gray-600">Followers</div>
            </div>
            <div className="text-center">
              <div className="text-2xl font-bold text-gray-900">0</div>
              <div className="text-sm text-gray-600">Following</div>
            </div>
          </div>

          <div className="flex justify-center gap-4 mb-8">
            <button className="flex items-center gap-2 px-6 py-3 bg-gray-100 hover:bg-gray-200 rounded-full">
              <Share2 className="w-5 h-5" />
              Share Profile
            </button>
            <button
              onClick={() => {
                setUser(null);
                setCurrentPage('welcome');
              }}
              className="flex items-center gap-2 px-6 py-3 bg-red-100 hover:bg-red-200 text-red-600 rounded-full"
            >
              <LogOut className="w-5 h-5" />
              Sign Out
            </button>
          </div>

          <div className="grid grid-cols-3 gap-4 mt-8">
            {savedDesigns.map((design) => (
              <div key={design.id} className="aspect-square bg-gray-200 rounded-xl overflow-hidden">
                <img src={design.image} alt="Saved" className="w-full h-full object-cover" />
              </div>
            ))}
          </div>
        </div>
      </div>
    );
  };

  // Dashboard with Sidebar
  const DashboardPage = () => {
    return (
      <div className="flex h-screen bg-gray-50">
        <div className="w-20 bg-white border-r border-gray-200 flex flex-col items-center py-6 gap-4">
          <div className="w-12 h-12 bg-gradient-to-br from-purple-600 to-pink-600 rounded-full flex items-center justify-center mb-4">
            <span className="text-white text-xl font-bold">D</span>
          </div>

          {[
            { icon: Home, key: 'home' },
            { icon: Compass, key: 'explore' },
            { icon: Plus, key: 'create' },
            { icon: User, key: 'profile' },
            { icon: Bell, key: 'notifications' },
            { icon: MessageCircle, key: 'messages' }
          ].map(({ icon: Icon, key }) => (
            <button
              key={key}
              onClick={() => setActiveTab(key)}
              className={`w-12 h-12 flex items-center justify-center rounded-xl transition ${activeTab === key ? 'bg-purple-100' : 'hover:bg-gray-100'
                }`}
            >
              <Icon className={`w-6 h-6 ${activeTab === key ? 'text-purple-600' : 'text-gray-600'}`} />
            </button>
          ))}

          <button className="w-12 h-12 flex items-center justify-center rounded-xl hover:bg-gray-100 mt-auto">
            <Settings className="w-6 h-6 text-gray-600" />
          </button>
        </div>

        <div className="flex-1 overflow-hidden">
          {activeTab === 'home' && <HomeFeed />}
          {activeTab === 'explore' && <ExplorePage />}
          {activeTab === 'create' && <CreatePage />}
          {activeTab === 'profile' && <ProfilePage />}
          {activeTab === 'notifications' && (
            <div className="h-full flex items-center justify-center">
              <div className="text-center">
                <Bell className="w-16 h-16 text-purple-600 mx-auto mb-4" />
                <h2 className="text-2xl font-bold text-gray-900 mb-2">No notifications yet</h2>
                <p className="text-gray-600">We'll notify you when something new happens</p>
              </div>
            </div>
          )}
          {activeTab === 'messages' && (
            <div className="h-full flex items-center justify-center">
              <div className="text-center">
                <MessageCircle className="w-16 h-16 text-purple-600 mx-auto mb-4" />
                <h2 className="text-2xl font-bold text-gray-900 mb-2">No messages yet</h2>
                <p className="text-gray-600">Start a conversation with other designers</p>
              </div>
            </div>
          )}
        </div>
      </div>
    );
  };

  if (currentPage === 'welcome') {
    return <WelcomePage />;
  }

  if (currentPage === 'onboarding') {
    return <OnboardingPage />;
  }

  return (
    <>
      <DashboardPage />
      {fullScreenImage && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black bg-opacity-90 p-4">
          <div className="absolute bottom-10 flex gap-4">
            <button
              onClick={() => handleDownload(fullScreenImage)}
              className="px-6 py-3 bg-purple-600 text-white rounded-full shadow-lg hover:bg-purple-700 transition flex items-center gap-2 font-bold"
            >
              <Download className="w-5 h-5" />
              Download Design
            </button>
            <button
              onClick={() => setFullScreenImage(null)}
              className="px-6 py-3 bg-white text-gray-900 rounded-full shadow-lg hover:bg-gray-100 transition flex items-center gap-2 font-bold"
            >
              <X className="w-5 h-5" />
              Close Preview
            </button>
          </div>
          <img src={fullScreenImage} alt="Full Screen" className="max-h-[80vh] max-w-full object-contain rounded-lg shadow-2xl" />
        </div>
      )}
    </>
  );
};

export default Desimorph;
