/**
 * Requires:
    - npm i temporal-polyfill
    - npm i tailwindcss @tailwindcss/vite
 * 
 */
import { defineConfig, type Plugin } from 'vite'
import tailwindcss from '@tailwindcss/vite'

/**
 *  Makes Temporal globally available, as if the browser shipped it natively.
 */
function temporal(): Plugin {
  return {
    name: 'temporal',
    transformIndexHtml: {
      /* Inject before Vite processes the HTML, so the bare import gets resolved 
      and bundled */
      order: 'pre',
      handler: () => [
        {
          tag: 'script',
          attrs: { type: 'module' },
          children: `import 'temporal-polyfill/global'`,
          injectTo: 'head-prepend',
        },
      ],
    },
  }
}



export default defineConfig({
  devtools: {
    /* Disable devtools for build */
    apply: 'serve',
  },
  plugins: [
    tailwindcss(),
    temporal(),
  ],
  server: {
    port: 3800,
  },
})
