import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react-swc'
import { resolve } from 'path'

export default defineConfig({
  plugins: [react()],
  root: resolve(__dirname, 'frontend'),
  base: '/static/dist/',
  resolve: {
    alias: {
      '@': resolve(__dirname, './frontend/src'),
    },
  },
  build: {
    outDir: resolve(__dirname, 'frontend/dist'),
    manifest: '.vite/manifest.json',
    emptyOutDir: true,
    rollupOptions: {
      input: {
        main: resolve(__dirname, 'frontend/src/main.jsx'),
      },
    },
  },
  server: {
    host: 'localhost',
    port: 5173,
    strictPort: true,
    cors: true,
    origin: 'http://localhost:5173',
  },
})