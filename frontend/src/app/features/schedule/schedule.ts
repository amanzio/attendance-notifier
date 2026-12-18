import { Component, inject, signal } from '@angular/core';
import { DatePipe } from '@angular/common';
import { HttpClient, HttpErrorResponse } from '@angular/common/http';

interface Course {
  id: string;
  title: string;
  starts_at: string;
  ends_at: string;
  trainer: { first_name: string; last_name: string };
  location: string | null;
  mode: 'on_site' | 'remote';
  status: 'scheduled' | 'cancelled';
  on_site_required: boolean;
  declaration_deadline: string | null;
}
interface SchedulePage {
  items: Course[];
  next_offset: number | null;
}

@Component({
  imports: [DatePipe],
  templateUrl: './schedule.html',
  styles: `
    :host {
      display: block;
      max-width: 60rem;
      margin: auto;
    }
    h1 {
      font: 700 2.8rem var(--serif);
      letter-spacing: -0.04em;
    }
    article {
      padding: 1rem;
      margin: 1rem 0;
      border-left: 4px solid var(--accent);
    }
    h2 {
      margin: 0.25rem 0;
      font-size: 1.15rem;
    }
    .actions {
      display: flex;
      align-items: center;
      gap: 0.7rem;
      flex-wrap: wrap;
    }
    form {
      margin-top: 1rem;
    }
    input {
      accent-color: var(--accent);
    }
    .cancel {
      color: var(--red-text);
      border-color: currentColor;
    }
    small {
      color: var(--muted);
    }
  `,
})
export class Schedule {
  private readonly http = inject(HttpClient);
  readonly trainer = signal(false);
  readonly dateFormat = "yyyy-MM-dd'T'HH:mm";
  readonly courses = signal<Course[]>([]);
  readonly message = signal('');
  readonly busy = signal(false);
  readonly next = signal<number | null>(null);
  readonly start = signal(this.weekStart());
  private weekStart() {
    const date = new Date();
    date.setHours(0, 0, 0, 0);
    date.setDate(date.getDate() - ((date.getDay() + 6) % 7));
    return date;
  }
  constructor() {
    this.http
      .get<{ role: string }>('/api/auth/me')
      .subscribe({
        next: (account) => this.trainer.set(account.role === 'trainer'),
        error: (err) => this.fail(err),
      });
    this.load();
  }
  move(days: number) {
    const date = new Date(this.start());
    date.setDate(date.getDate() + days);
    this.start.set(date);
    this.load();
  }
  load(offset = 0) {
    const end = new Date(this.start());
    end.setDate(end.getDate() + 7);
    this.busy.set(true);
    this.message.set('');
    this.next.set(null);
    if (!offset) this.courses.set([]);
    this.http
      .get<SchedulePage>('/api/sessions', {
        params: {
          from: this.start().toISOString(),
          to: end.toISOString(),
          offset,
        },
      })
      .subscribe({
        next: (page) => {
          this.courses.update((rows) => rows.concat(page.items));
          this.next.set(page.next_offset);
          this.busy.set(false);
        },
        error: (err) => this.fail(err),
      });
  }
  save(course: Course, deadline: string, required: boolean) {
    this.mutate(course, {
      declaration_deadline: deadline ? new Date(deadline).toISOString() : null,
      on_site_required: required,
    });
  }
  cancel(course: Course) {
    if (confirm('Annuler cette séance et avertir les étudiants inscrits ?'))
      this.mutate(course);
  }
  private mutate(course: Course, patch?: object) {
    const url = '/api/sessions/' + course.id;
    this.busy.set(true);
    this.message.set('');
    const request = patch
      ? this.http.patch<Course>(url, patch)
      : this.http.put<Course>(url + '/cancellation', null);
    request.subscribe({
      next: (updated) => {
        this.courses.update((rows) =>
          rows.map((row) => (row.id === updated.id ? updated : row)),
        );
        this.busy.set(false);
        this.message.set(
          patch
            ? 'Séance mise à jour.'
            : 'Séance annulée. Les inscrits ont été avertis.',
        );
      },
      error: (err) => this.fail(err),
    });
  }
  private fail(error: HttpErrorResponse) {
    this.busy.set(false);
    this.message.set(
      error.status === 401
        ? 'Connectez-vous pour consulter votre horaire.'
        : error.status === 403
          ? 'Modification réservée au formateur de la séance.'
          : error.status === 422
            ? 'Vérifiez les dates de la séance et de l’échéance.'
            : (error.error?.detail?.message ??
              'Opération impossible. Réessayez.'),
    );
  }
}
