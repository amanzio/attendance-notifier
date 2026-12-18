import { Routes } from '@angular/router';

export const routes: Routes = [
  {
    path: '',
    loadComponent: () =>
      import('./features/foundation-preview/foundation-preview').then(
        (module) => module.FoundationPreview,
      ),
    title: 'Aperçu de l’agenda · attandance-notifer',
  },
  { path: '**', redirectTo: '' },
];
