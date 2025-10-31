# InboxFlow Frontend - Next.js

Next.js frontend for the InboxFlow AI Agent application.

## Features

- Modern Next.js 14 with App Router
- TypeScript for type safety
- Tailwind CSS for styling
- Responsive chat interface
- Real-time message updates
- Beautiful UI with Lucide icons

## Installation

1. Install dependencies:
```bash
npm install
```

2. Configure environment:
```bash
cp .env.local.example .env.local
# Edit .env.local if needed
```

## Running

Development mode:
```bash
npm run dev
```

Production build:
```bash
npm run build
npm start
```

Lint:
```bash
npm run lint
```

## Project Structure

```
frontend/
├── src/
│   ├── app/
│   │   ├── layout.tsx      # Root layout
│   │   ├── page.tsx        # Home page
│   │   └── globals.css     # Global styles
│   ├── components/
│   │   ├── ChatInterface.tsx   # Main chat component
│   │   ├── ChatMessage.tsx     # Message display
│   │   └── ChatInput.tsx       # Message input
│   ├── lib/
│   │   ├── api.ts          # API client
│   │   └── utils.ts        # Utilities
│   └── types/
│       └── index.ts        # TypeScript types
├── public/                 # Static assets
├── package.json
├── tsconfig.json
├── tailwind.config.ts
└── next.config.js
```

## Customization

### Styling

Edit Tailwind CSS variables in `src/app/globals.css`:

```css
:root {
  --primary: 221.2 83.2% 53.3%;
  --background: 0 0% 100%;
  /* ... */
}
```

### API Configuration

Edit `src/lib/api.ts` to customize API client behavior.

### Components

All components are in `src/components/`:
- `ChatInterface.tsx` - Main chat container
- `ChatMessage.tsx` - Individual message display
- `ChatInput.tsx` - Message input form

## Adding New Features

### Adding a New Page

Create a new file in `src/app/`:
```typescript
// src/app/tasks/page.tsx
export default function TasksPage() {
  return <div>Tasks Page</div>
}
```

### Adding a New Component

Create a new file in `src/components/`:
```typescript
// src/components/NewComponent.tsx
export default function NewComponent() {
  return <div>New Component</div>
}
```

### Adding API Methods

Edit `src/lib/api.ts`:
```typescript
export const api = {
  // ... existing methods
  async newMethod() {
    const response = await apiClient.get('/api/new-endpoint');
    return response.data;
  },
}
```

## Environment Variables

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Note: All variables must be prefixed with `NEXT_PUBLIC_` to be accessible in the browser.
