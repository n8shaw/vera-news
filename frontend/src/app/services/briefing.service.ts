import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface Briefing {
  audio_url: string;
  citations: any[];
  created_at: string;
}

@Injectable({
  providedIn: 'root'
})
export class BriefingService {
  private apiUrl = 'http://localhost:8000/api/generate/';

  constructor(private http: HttpClient) { }

  generateBriefing(topics: string[]): Observable<Briefing> {
    return this.http.post<Briefing>(this.apiUrl, { topics });
  }
}
