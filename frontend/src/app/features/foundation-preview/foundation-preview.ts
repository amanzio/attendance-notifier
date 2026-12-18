import { Component, signal } from '@angular/core';

import { PreviewStatus, StatusBadge } from '../../shared/ui/status-badge';

interface PreviewCourse {
  readonly title: string;
  readonly time: string;
  readonly details: string;
  readonly mark: string;
  readonly status: PreviewStatus;
  readonly featured?: boolean;
}

@Component({
  imports: [StatusBadge],
  templateUrl: './foundation-preview.html',
  styleUrl: './foundation-preview.scss',
})
export class FoundationPreview {
  protected readonly courses: readonly PreviewCourse[] = [
    {
      title: 'Développement Web',
      time: '08:30–10:00',
      details: 'Salle A102 · David Lefèvre',
      mark: '</>',
      status: 'on_site',
    },
    {
      title: 'Bases de données',
      time: '10:15–11:45',
      details: 'À distance · Camille Leroy',
      mark: '▤',
      status: 'remote',
    },
    {
      title: 'Gestion de projet',
      time: '13:30–15:00',
      details: 'Salle B204 · David Lefèvre',
      mark: '▥',
      status: 'undeclared',
      featured: true,
    },
    {
      title: 'Anglais professionnel',
      time: '15:15–16:45',
      details: 'Salle B101 · Alice Lambert',
      mark: 'Aₓ',
      status: 'undeclared',
    },
  ];

  protected readonly weeks = [
    [null, null, 1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10, 11, 12],
    [13, 14, 15, 16, 17, 18, 19],
    [20, 21, 22, 23, 24, 25, 26],
    [27, 28, 29, 30, 31, null, null],
  ];

  protected readonly statuses: readonly PreviewStatus[] = ['on_site', 'remote', 'absent', 'undeclared'];
  protected readonly exampleStatus = signal<PreviewStatus>('undeclared');
}
