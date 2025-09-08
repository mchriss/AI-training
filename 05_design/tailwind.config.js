import { defineConfig } from '@tailwindcss/postcss';

export default defineConfig({
  content: ['./src/**/*.{html,js,svelte,ts}'],
  theme: {
    extend: {
      fontFamily: {
        'inter': ['Inter', 'sans-serif'],
      },
      colors: {
        primary: '#030213',
        'primary-hover': '#1a1a2e',
      },
      spacing: {
        '15': '3.75rem',
        '18': '4.5rem',
        '88': '22rem',
        '100': '25rem',
        '112': '28rem',
        '128': '32rem',
      },
      width: {
        '66': '16.5rem',
        '105': '26.25rem',
      },
      height: {
        '58.75': '14.6875rem',
      },
    },
  },
});
