import { useState } from 'react';
import { ChevronLeft, ChevronDown } from 'lucide-react';
import { BackgroundWrapper } from './BackgroundWrapper';

interface WelcomePageProps {
  onComplete: () => void;
  userEmail: string;
}

export function WelcomePage({ onComplete, userEmail }: WelcomePageProps) {
  const [step, setStep] = useState(1);
  const [name, setName] = useState('');
  const [gender, setGender] = useState('');
  const [country, setCountry] = useState('');
  const [language, setLanguage] = useState('');

  const handleNameContinue = () => {
    if (name.trim()) {
      setStep(2);
    }
  };

  const handleGenderSelect = (selectedGender: string) => {
    setGender(selectedGender);
    // Move to next step after selection
    setTimeout(() => {
      setStep(3);
    }, 300);
  };

  const handleLocationContinue = () => {
    if (country && language) {
      setStep(4);
    }
  };

  const handleBack = () => {
    if (step > 1) {
      setStep(step - 1);
    }
  };

  return (
    <BackgroundWrapper>
      <div className="fixed inset-0 flex items-center justify-center">
        <div className="bg-white rounded-3xl shadow-2xl p-12 max-w-md w-full mx-4 relative">
        {/* Back Button */}
        {step > 1 && (
          <button
            onClick={handleBack}
            className="absolute top-8 left-8 w-10 h-10 flex items-center justify-center rounded-full hover:bg-gray-100 transition-colors"
          >
            <ChevronLeft className="w-6 h-6 text-gray-700" />
          </button>
        )}

        {/* Progress Indicator */}
        <div className="flex gap-2 mb-8 justify-center">
          <div className={`h-1 w-16 rounded-full ${step >= 1 ? 'bg-purple-600' : 'bg-gray-300'}`}></div>
          <div className={`h-1 w-16 rounded-full ${step >= 2 ? 'bg-purple-600' : 'bg-gray-300'}`}></div>
          <div className={`h-1 w-16 rounded-full ${step >= 3 ? 'bg-purple-600' : 'bg-gray-300'}`}></div>
        </div>

        {/* Step 1: Name */}
        {step === 1 && (
          <>
            {/* Header */}
            <div className="mb-8">
              <h1 className="text-4xl mb-4 text-gray-900">
                Nice to meet you! What's your name?
              </h1>
              <p className="text-gray-600">
                Your answers to the next few questions will help us find the right ideas for you
              </p>
            </div>

            {/* Name Input */}
            <div className="mb-8">
              <label htmlFor="name" className="block text-gray-700 mb-3">
                Name
              </label>
              <input
                type="text"
                id="name"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="Enter your name"
                className="w-full px-4 py-4 border-2 border-gray-300 rounded-2xl focus:outline-none focus:border-purple-600 transition-colors text-lg"
                autoFocus
              />
              <p className="text-sm text-gray-500 mt-3">
                {userEmail}
              </p>
            </div>

            {/* Continue Button */}
            <button
              onClick={handleNameContinue}
              disabled={!name.trim()}
              className={`w-full py-4 rounded-full transition-colors text-lg ${
                name.trim()
                  ? 'bg-purple-600 text-white hover:bg-purple-700'
                  : 'bg-gray-200 text-gray-400 cursor-not-allowed'
              }`}
            >
              Continue
            </button>

            {/* Footer */}
            <p className="text-center text-sm text-gray-600 mt-6">
              Already have a desimorph account?{' '}
              <button className="text-gray-900 hover:underline">
                Log in instead
              </button>
            </p>
          </>
        )}

        {/* Step 2: Gender Identification */}
        {step === 2 && (
          <>
            {/* Header */}
            <div className="mb-8 text-center">
              <h1 className="text-4xl mb-4 text-gray-900">
                How do you identify?
              </h1>
              <p className="text-gray-600">
                This information will always be private
              </p>
            </div>

            {/* Gender Options */}
            <div className="space-y-4 mb-8">
              <button
                onClick={() => handleGenderSelect('Female')}
                className="w-full py-4 rounded-2xl bg-gray-100 hover:bg-gray-200 transition-colors text-lg text-gray-900"
              >
                Female
              </button>
              <button
                onClick={() => handleGenderSelect('Male')}
                className="w-full py-4 rounded-2xl bg-gray-100 hover:bg-gray-200 transition-colors text-lg text-gray-900"
              >
                Male
              </button>
              <button
                onClick={() => handleGenderSelect('Other')}
                className="w-full py-4 rounded-2xl bg-gray-100 hover:bg-gray-200 transition-colors text-lg text-gray-900"
              >
                Other
              </button>
            </div>
          </>
        )}

        {/* Step 3: Location & Language */}
        {step === 3 && (
          <>
            {/* Header */}
            <div className="mb-8 text-center">
              <h1 className="text-4xl mb-4 text-gray-900">
                Where do you live, and what language do you speak?
              </h1>
              <p className="text-gray-600">
                This information will always be private
              </p>
            </div>

            {/* Form Fields */}
            <div className="space-y-4 mb-8">
              {/* Country Dropdown */}
              <div className="relative">
                <label className="block text-sm text-gray-700 mb-2">
                  Country
                </label>
                <select
                  value={country}
                  onChange={(e) => setCountry(e.target.value)}
                  className="w-full px-4 py-4 border-2 border-gray-300 rounded-2xl focus:outline-none focus:border-purple-600 transition-colors text-lg appearance-none bg-white"
                >
                  <option value="">Select country</option>
                  <option value="India (भारत)">India (भारत)</option>
                  <option value="United States">United States</option>
                  <option value="United Kingdom">United Kingdom</option>
                  <option value="Canada">Canada</option>
                  <option value="Australia">Australia</option>
                  <option value="France">France</option>
                  <option value="Germany">Germany</option>
                  <option value="Italy">Italy</option>
                  <option value="Japan">Japan</option>
                  <option value="China">China</option>
                </select>
                <ChevronDown className="absolute right-4 top-[52px] w-5 h-5 text-gray-500 pointer-events-none" />
              </div>

              {/* Language Dropdown */}
              <div className="relative">
                <label className="block text-sm text-gray-700 mb-2">
                  Language
                </label>
                <select
                  value={language}
                  onChange={(e) => setLanguage(e.target.value)}
                  className="w-full px-4 py-4 border-2 border-gray-300 rounded-2xl focus:outline-none focus:border-purple-600 transition-colors text-lg appearance-none bg-white"
                >
                  <option value="">Select language</option>
                  <option value="English (US)">English (US)</option>
                  <option value="English (UK)">English (UK)</option>
                  <option value="Hindi">Hindi</option>
                  <option value="Spanish">Spanish</option>
                  <option value="French">French</option>
                  <option value="German">German</option>
                  <option value="Italian">Italian</option>
                  <option value="Japanese">Japanese</option>
                  <option value="Chinese">Chinese</option>
                </select>
                <ChevronDown className="absolute right-4 top-[52px] w-5 h-5 text-gray-500 pointer-events-none" />
              </div>
            </div>

            {/* Continue Button */}
            <button
              onClick={handleLocationContinue}
              disabled={!country || !language}
              className={`w-full py-4 rounded-full transition-colors text-lg ${
                country && language
                  ? 'bg-purple-600 text-white hover:bg-purple-700'
                  : 'bg-gray-200 text-gray-400 cursor-not-allowed'
              }`}
            >
              Continue
            </button>
          </>
        )}

        {/* Step 4: Primary Interest */}
        {step === 4 && (
          <>
            <div className="mb-8 text-center">
              <h1 className="text-4xl mb-4 text-gray-900">
                What brings you to desimorph?
              </h1>
              <p className="text-gray-600">
                Select your primary interest
              </p>
            </div>

            {/* Interest Options */}
            <div className="space-y-4 mb-8">
              <button
                onClick={() => onComplete()}
                className="w-full py-4 rounded-2xl bg-gray-100 hover:bg-gray-200 transition-colors text-lg text-gray-900"
              >
                Create fashion designs
              </button>
              <button
                onClick={() => onComplete()}
                className="w-full py-4 rounded-2xl bg-gray-100 hover:bg-gray-200 transition-colors text-lg text-gray-900"
              >
                Find inspiration
              </button>
              <button
                onClick={() => onComplete()}
                className="w-full py-4 rounded-2xl bg-gray-100 hover:bg-gray-200 transition-colors text-lg text-gray-900"
              >
                Learn design techniques
              </button>
              <button
                onClick={() => onComplete()}
                className="w-full py-4 rounded-2xl bg-gray-100 hover:bg-gray-200 transition-colors text-lg text-gray-900"
              >
                Showcase my work
              </button>
            </div>
          </>
        )}
        </div>
      </div>
    </BackgroundWrapper>
  );
}