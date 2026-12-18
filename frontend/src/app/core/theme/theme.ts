import { DOCUMENT } from '@angular/common';
import { inject, Injectable, signal } from '@angular/core';

type ThemeName = 'light' | 'dark';

const preferenceKey = 'attendance-theme';

@Injectable({ providedIn: 'root' })
export class Theme {
  private readonly document = inject(DOCUMENT);
  private readonly view = this.document.defaultView;
  private readonly preference = signal<ThemeName | null>(this.readPreference());
  private readonly media = this.view?.matchMedia?.('(prefers-color-scheme: dark)');
  private readonly activeTheme = signal<ThemeName>(this.getTheme());
  readonly current = this.activeTheme.asReadonly();

  constructor() {
    this.applyTheme();
    this.media?.addEventListener('change', this.onSystemChange);
  }

  toggle(): void {
    const next = this.current() === 'dark' ? 'light' : 'dark';
    this.preference.set(next);
    try {
      this.view?.localStorage.setItem(preferenceKey, next);
    } catch {
      // A theme can still be selected for this tab if storage is unavailable.
    }
    this.applyTheme();
  }

  ngOnDestroy(): void {
    this.media?.removeEventListener('change', this.onSystemChange);
  }

  private readonly onSystemChange = (): void => this.applyTheme();

  private readPreference(): ThemeName | null {
    try {
      const value = this.view?.localStorage.getItem(preferenceKey);
      return value === 'light' || value === 'dark' ? value : null;
    } catch {
      return null;
    }
  }

  private getTheme(): ThemeName {
    return this.preference() ?? (this.media?.matches ? 'dark' : 'light');
  }

  private applyTheme(): void {
    const theme = this.getTheme();
    this.activeTheme.set(theme);
    this.document.documentElement.dataset['theme'] = theme;
  }
}
