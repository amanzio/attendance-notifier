import { TestBed } from '@angular/core/testing';
import { provideRouter } from '@angular/router';
import { afterEach, describe, expect, it } from 'vitest';

import { AppShell } from './app-shell';

describe('AppShell', () => {
  afterEach(() => {
    localStorage.removeItem('attendance-theme');
    delete document.documentElement.dataset['theme'];
  });

  it('switches the theme and persists the new preference', async () => {
    localStorage.setItem('attendance-theme', 'light');
    TestBed.configureTestingModule({
      imports: [AppShell],
      providers: [provideRouter([])],
    });

    const fixture = TestBed.createComponent(AppShell);
    await fixture.whenStable();
    const button: HTMLButtonElement = fixture.nativeElement.querySelector('.theme-switch');

    expect(button.getAttribute('aria-pressed')).toBe('false');
    button.click();
    await fixture.whenStable();

    expect(button.getAttribute('aria-pressed')).toBe('true');
    expect(document.documentElement.dataset['theme']).toBe('dark');
    expect(localStorage.getItem('attendance-theme')).toBe('dark');
  });
});
