import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,          // You can change to any port you want
    open: true,          // Opens browser automatically
    cors: true
  },
  resolve: {
    alias: {
      '@': '/src'        // Allows cleaner imports like import Button from "@/components/Button"
    }
  }
})
