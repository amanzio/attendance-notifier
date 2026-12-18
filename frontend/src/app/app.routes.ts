import { Routes } from '@angular/router';

export const routes: Routes = [
  {
    path: '',
    pathMatch: 'full',
    loadComponent: () =>
      import('./features/schedule/schedule').then((module) => module.Schedule),
    title: 'Mon horaire',
  },
  {
    path: 'apercu',
    loadComponent: () =>
      import('./features/foundation-preview/foundation-preview').then(
        (module) => module.FoundationPreview,
      ),
    title: 'Aperçu de l’agenda · attandance-notifer',
  },
  { path: '**', redirectTo: '' },
];
