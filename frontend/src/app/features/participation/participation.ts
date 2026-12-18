import { Component, inject, input, signal, OnInit } from '@angular/core';
import { DatePipe } from '@angular/common';
import { HttpClient, HttpErrorResponse } from '@angular/common/http';
import { StatusBadge, PreviewStatus } from '../../shared/ui/status-badge';

type Choice = Exclude<PreviewStatus, 'undeclared'>;
interface Declaration {
  choice: Choice;
  absence_reason: string | null;
}
interface HistoryPage {
  items: {
    session: { id: string; title: string; starts_at: string; status: string };
    participation: Declaration | null;
    effective_attendance: { choice: Choice } | null;
  }[];
  next_offset: number | null;
}

@Component({
  selector: 'app-participation',
  imports: [StatusBadge],
  template: `
    @if (loaded()) {
      <p>
        Ma participation
        <app-status-badge [status]="saved()?.choice ?? 'undeclared'" />
      </p>
      @if (!closed()) {
        <form (submit)="$event.preventDefault(); save()">
          <fieldset [disabled]="busy()">
            <legend>
              {{
                saved()
                  ? 'Modifier ma déclaration'
                  : 'Déclarer ma participation'
              }}
            </legend>
            @for (option of options; track option.value) {
              <label
                ><input
                  type="radio"
                  name="choice"
                  [checked]="choice() === option.value"
                  [disabled]="requiredOnSite() && option.value === 'remote'"
                  (change)="choice.set(option.value)"
                />{{ option.label }}</label
              >
            }
            @if (choice() === 'absent') {
              <label class="field"
                >Motif d’absence (facultatif)<input
                  #reasonInput
                  maxlength="500"
                  [value]="reason()"
                  (input)="reason.set(reasonInput.value)"
              /></label>
            }
            <button
              class="button"
              [disabled]="
                !choice() || (requiredOnSite() && choice() === 'remote')
              "
            >
              Enregistrer ma participation
            </button>
          </fieldset>
        </form>
      } @else {
        <small>Déclarations closes</small>
        @if (saved()?.absence_reason) {
          <p>{{ saved()?.absence_reason }}</p>
        }
      }
    }
    <p role="status">{{ message() }}</p>
  `,
  styles: `
    fieldset {
      display: flex;
      flex-wrap: wrap;
      gap: 0.8rem;
      align-items: center;
      border: 1px solid var(--border);
      border-radius: var(--radius);
      min-width: 0;
    }
    label {
      padding: 0.45rem 0;
    }
    input {
      accent-color: var(--accent);
    }
  `,
})
export class ParticipationEditor implements OnInit {
  readonly sessionId = input.required<string>();
  readonly deadline = input.required<string>();
  readonly requiredOnSite = input.required<boolean>();
  private http = inject(HttpClient);
  readonly options = [
    { value: 'on_site', label: 'Présentiel' },
    { value: 'remote', label: 'Distanciel' },
    { value: 'absent', label: 'Absence' },
  ] as const;
  readonly saved = signal<Declaration | null>(null);
  readonly choice = signal<Choice | null>(null);
  readonly reason = signal('');
  readonly message = signal('Chargement…');
  readonly loaded = signal(false);
  readonly busy = signal(false);
  private get url() {
    return '/api/sessions/' + this.sessionId() + '/participation/me';
  }
  closed() {
    return Date.now() >= Date.parse(this.deadline());
  }
  ngOnInit() {
    this.http.get<Declaration | null>(this.url).subscribe({
      next: (data) => {
        this.saved.set(data);
        this.choice.set(data?.choice ?? null);
        this.reason.set(data?.absence_reason ?? '');
        this.loaded.set(true);
        this.message.set('');
      },
      error: () =>
        this.message.set('Déclaration indisponible. Rechargez la page.'),
    });
  }
  save() {
    if (this.busy() || !this.choice() || this.closed()) return;
    this.busy.set(true);
    this.http
      .put<Declaration>(this.url, {
        choice: this.choice(),
        absence_reason:
          this.choice() === 'absent' ? this.reason().trim() || null : null,
      })
      .subscribe({
        next: (data) => {
          this.saved.set(data);
          this.reason.set(data.absence_reason ?? '');
          this.busy.set(false);
          this.message.set('Participation enregistrée.');
        },
        error: (err: HttpErrorResponse) => {
          this.busy.set(false);
          this.message.set(
            err.error?.detail?.message ??
              'Enregistrement impossible. Réessayez.',
          );
        },
      });
  }
}

@Component({
  selector: 'app-participation-history',
  imports: [StatusBadge, DatePipe],
  template: `
    <button
      class="button button--secondary"
      [attr.aria-expanded]="open()"
      (click)="toggle()"
    >
      Mon historique
    </button>
    @if (open()) {
      <h2>Mes participations passées</h2>
      @for (entry of rows(); track entry.session.id) {
        <p>
          {{ entry.session.starts_at | date: 'dd/MM/yyyy HH:mm' }} ·
          {{ entry.session.title }}
          @if (entry.session.status === 'cancelled') {
            (annulée)
          }
          <app-status-badge
            [status]="entry.participation?.choice ?? 'undeclared'"
          />
          @if (entry.participation?.absence_reason) {
            · {{ entry.participation?.absence_reason }}
          }
          @if (entry.effective_attendance) {
            · Présence effective
            <app-status-badge [status]="entry.effective_attendance.choice" />
          }
        </p>
      }
      <p role="status">{{ message() }}</p>
      @if (next() !== null) {
        <button class="button" (click)="load(next()!)">Voir la suite</button>
      }
    }
  `,
})
export class ParticipationHistory {
  private http = inject(HttpClient);
  readonly open = signal(false);
  readonly rows = signal<HistoryPage['items']>([]);
  readonly next = signal<number | null>(null);
  readonly message = signal('');
  toggle() {
    this.open.update((v) => !v);
    if (this.open() && !this.rows().length) this.load(0);
  }
  load(offset: number) {
    if (this.message() === 'Chargement…') return;
    this.next.set(null);
    this.message.set('Chargement…');
    this.http
      .get<HistoryPage>('/api/me/participations', { params: { offset } })
      .subscribe({
        next: (page) => {
          this.rows.update((rows) => rows.concat(page.items));
          this.next.set(page.next_offset);
          this.message.set(this.rows().length ? '' : 'Aucune séance passée.');
        },
        error: () => this.message.set('Historique indisponible.'),
      });
  }
}
