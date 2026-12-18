import { TestBed } from '@angular/core/testing';
import { provideHttpClient } from '@angular/common/http';
import {
  provideHttpClientTesting,
  HttpTestingController,
} from '@angular/common/http/testing';
import { it, expect } from 'vitest';
import { Schedule } from '../schedule/schedule';

it('lets a student declare an absence, edit it and open history from the agenda', () => {
  TestBed.configureTestingModule({
    imports: [Schedule],
    providers: [provideHttpClient(), provideHttpClientTesting()],
  });
  const http = TestBed.inject(HttpTestingController);
  const fixture = TestBed.createComponent(Schedule);
  const root: HTMLElement = fixture.nativeElement;
  http.expectOne('/api/auth/me').flush({ role: 'student' });
  http
    .expectOne((req) => req.url === '/api/sessions')
    .flush({
      items: [
        {
          id: 'one',
          title: 'Cours',
          trainer: { first_name: 'A', last_name: 'B' },
          mode: 'on_site',
          status: 'scheduled',
          starts_at: '2099-01-01T10:00:00Z',
          ends_at: '2099-01-01T11:00:00Z',
        },
      ],
      next_offset: null,
    });
  fixture.detectChanges();
  const url = '/api/sessions/one/participation/me';
  http.expectOne(url).flush(null);
  fixture.detectChanges();
  const radios = root.querySelectorAll<HTMLInputElement>('input[type=radio]');
  expect(radios.length).toBe(3);
  radios[2].click();
  fixture.detectChanges();
  const reason = root.querySelector<HTMLInputElement>('input[maxlength]')!;
  reason.value = 'Exemple';
  reason.dispatchEvent(new Event('input'));
  for (const choice of ['absent', 'on_site']) {
    if (choice === 'on_site') radios[0].click();
    fixture.detectChanges();
    root.querySelector<HTMLButtonElement>('fieldset button')!.click();
    const request = http.expectOne(url);
    expect(request.request.method).toBe('PUT');
    expect(request.request.body).toEqual({
      choice,
      absence_reason: choice === 'absent' ? 'Exemple' : null,
    });
    request.flush(request.request.body);
    fixture.detectChanges();
  }
  root
    .querySelector<HTMLButtonElement>('app-participation-history button')!
    .click();
  http
    .expectOne((req) => req.url === '/api/me/participations')
    .flush({ items: [], next_offset: null });
  fixture.detectChanges();
  expect(root.textContent).toContain('Aucune séance passée');
  http.verify();
});
