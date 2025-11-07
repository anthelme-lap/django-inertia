import React from 'react'
import { createRoot } from 'react-dom/client'
import { createInertiaApp } from '@inertiajs/react'
import './shared/styles/index.css'



createInertiaApp({
  resolve: name => {
    // Charger les pages depuis les modules
    const pages = import.meta.glob('./modules/**/pages/*.jsx', { eager: true })
    const sharedPages = import.meta.glob('./shared/pages/*.jsx', { eager: true })

    // Chercher d'abord dans les modules
    for (const path in pages) {
      if (path.includes(`/${name}.jsx`)) {
        return pages[path]
      }
    }

    // Puis dans les pages partagées
    for (const path in sharedPages) {
      if (path.includes(`/${name}.jsx`)) {
        return sharedPages[path]
      }
    }

    throw new Error(`Page not found: ${name}`)
  },
  setup({ el, App, props }) {
    createRoot(el).render(<App {...props} />)
  },
})
