import { Component, signal } from '@angular/core';

import { PreviewStatus, StatusBadge } from '../../shared/ui/status-badge';

interface PreviewCourse {
  readonly title: string;
  readonly startsAt: string;
  readonly endsAt: string;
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
      startsAt: '08:30',
      endsAt: '10:00',
      details: 'Salle A102 · David Lefèvre',
      mark: '</>',
      status: 'on_site',
    },
    {
      title: 'Bases de données',
      startsAt: '10:15',
      endsAt: '11:45',
      details: 'À distance · Camille Leroy',
      mark: '▤',
      status: 'remote',
    },
    {
      title: 'Gestion de projet',
      startsAt: '13:30',
      endsAt: '15:00',
      details: 'Salle B204 · David Lefèvre',
      mark: '▥',
      status: 'undeclared',
      featured: true,
    },
    {
      title: 'Anglais professionnel',
      startsAt: '15:15',
      endsAt: '16:45',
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

  protected readonly statuses: readonly PreviewStatus[] = [
    'on_site',
    'remote',
    'absent',
    'undeclared',
  ];
  protected readonly exampleStatus = signal<PreviewStatus>('undeclared');
}
