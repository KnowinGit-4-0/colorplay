import React from 'react';

const Button49 = ({ text = "Button 49" }) => {
  return (
    <button className="bg-amber-500 hover:bg-amber-600 text-white font-medium py-3 px-5 rounded-lg border-r-4 border-amber-400 transition duration-300">
      {text}
    </button>
  );
};

export default Button49;
