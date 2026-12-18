import { Component, input } from '@angular/core';

const labels = {
  on_site: 'Présentiel',
  remote: 'Distanciel',
  absent: 'Absence',
  undeclared: 'Non renseigné',
};

export type PreviewStatus = keyof typeof labels;

@Component({
  selector: 'app-status-badge',
  template: '<span [class]="status()"><i aria-hidden="true"></i>{{ labels[status()] }}</span>',
  styles: `
    span {
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
      padding: 0.25rem 0.55rem;
      border-radius: 0.4rem;
      background: var(--neutral-bg);
      color: var(--text);
      font-size: 0.75rem;
      font-weight: 750;
      white-space: nowrap;
    }

    i {
      width: 0.48rem;
      height: 0.48rem;
      border-radius: 50%;
      background: currentColor;
    }

    .on_site {
      background: var(--green-bg);
      color: var(--green-text);
    }

    .remote {
      background: var(--blue-bg);
      color: var(--blue-text);
    }

    .absent {
      background: var(--red-bg);
      color: var(--red-text);
    }
  `,
})
export class StatusBadge {
  readonly status = input.required<PreviewStatus>();
  protected readonly labels = labels;
}
