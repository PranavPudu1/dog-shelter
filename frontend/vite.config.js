import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    // Proxy: When the React dev server sees a request starting with /api,
    // it forwards it to Flask (port 5000) instead of trying to handle it itself.
    // This means in your React code you just write fetch('/api/dogs')
    // and it "just works" — no need to hardcode http://localhost:5000.
    proxy: {
      '/api': {
        target: 'http://localhost:5000',
        changeOrigin: true,
      },
    },
  },
})
