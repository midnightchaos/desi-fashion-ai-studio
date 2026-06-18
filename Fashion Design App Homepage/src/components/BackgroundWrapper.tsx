import { ReactNode } from 'react';
import img1 from 'figma:asset/cbaeeb5a3d7c92789f7e4efceaf748ce3135c5a5.png';
import img2 from 'figma:asset/558ba56b1dd21d03d5521a94ed49a5274cb559f2.png';
import img3 from 'figma:asset/6ef783df0e4ae9c98320baa29cdf08ca5631cf95.png';

interface BackgroundWrapperProps {
  children: ReactNode;
}

export function BackgroundWrapper({ children }: BackgroundWrapperProps) {
  return (
    <div className="relative min-h-screen">
      {/* Background Images */}
      <div className="fixed inset-0 z-0 overflow-hidden">
        {/* Top Left Image */}
        <div className="absolute top-0 left-0 w-1/3 h-1/2 opacity-20">
          <img 
            src={img1} 
            alt="" 
            className="w-full h-full object-cover"
          />
        </div>
        
        {/* Top Right Image */}
        <div className="absolute top-0 right-0 w-1/3 h-1/2 opacity-20">
          <img 
            src={img2} 
            alt="" 
            className="w-full h-full object-cover"
          />
        </div>
        
        {/* Bottom Center Image */}
        <div className="absolute bottom-0 left-1/2 -translate-x-1/2 w-1/3 h-1/2 opacity-20">
          <img 
            src={img3} 
            alt="" 
            className="w-full h-full object-cover"
          />
        </div>
        
        {/* Overlay gradient for better text readability */}
        <div className="absolute inset-0 bg-white/60"></div>
      </div>
      
      {/* Content */}
      <div className="relative z-10">
        {children}
      </div>
    </div>
  );
}