import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { BriefingService, Briefing } from '../../services/briefing.service';
import { HttpClientModule } from '@angular/common/http';

@Component({
    selector: 'app-dashboard',
    standalone: true,
    imports: [CommonModule, FormsModule, HttpClientModule],
    templateUrl: './dashboard.component.html',
    styleUrls: ['./dashboard.component.scss']
})
export class DashboardComponent {
    topicsInput: string = '';
    topics: string[] = [];
    briefing: Briefing | null = null;
    isLoading: boolean = false;
    error: string | null = null;

    constructor(private briefingService: BriefingService) { }

    addTopic() {
        if (this.topicsInput.trim()) {
            this.topics.push(this.topicsInput.trim());
            this.topicsInput = '';
        }
    }

    removeTopic(index: number) {
        this.topics.splice(index, 1);
    }

    generateBriefing() {
        if (this.topics.length === 0) return;

        this.isLoading = true;
        this.error = null;
        this.briefing = null;

        this.briefingService.generateBriefing(this.topics).subscribe({
            next: (data) => {
                this.briefing = data;
                this.isLoading = false;
            },
            error: (err) => {
                this.error = err.error?.error || 'An error occurred.';
                this.isLoading = false;
            }
        });
    }
}
