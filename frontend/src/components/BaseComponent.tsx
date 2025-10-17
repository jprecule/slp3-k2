"""
Componentes base para React
"""

import React from 'react';

export interface BaseComponentProps {
  className?: string;
  children?: React.ReactNode;
}

export const BaseComponent: React.FC<BaseComponentProps> = ({ 
  className = '', 
  children 
}) => {
  return (
    <div className={`base-component ${className}`}>
      {children}
    </div>
  );
};
