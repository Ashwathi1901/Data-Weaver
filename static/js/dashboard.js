// Dashboard JavaScript
class DataMashupDashboard {
    constructor() {
        this.currentMashup = 'weather-food';
        this.charts = {};
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.loadMashupData(this.currentMashup);
    }

    setupEventListeners() {
        // Use event delegation for all mashup buttons (existing and future ones)
        document.addEventListener('click', (e) => {
            if (e.target.classList.contains('mashup-btn')) {
                // Update active button
                document.querySelectorAll('.mashup-btn').forEach(b => b.classList.remove('active'));
                e.target.classList.add('active');
                
                // Load new mashup data
                this.currentMashup = e.target.dataset.mashup;
                this.loadMashupData(this.currentMashup);
            }
        });

        // More mashups button
        const moreMashupsBtn = document.getElementById('moreMashupsBtn');
        const additionalMashups = document.getElementById('additionalMashups');
        
        if (moreMashupsBtn && additionalMashups) {
            moreMashupsBtn.addEventListener('click', () => {
                additionalMashups.classList.toggle('show');
                
                // Update button text
                if (additionalMashups.classList.contains('show')) {
                    moreMashupsBtn.textContent = '🔼 Hide other combinations';
                } else {
                    moreMashupsBtn.textContent = '🎲 Wanna try some other mashes?';
                }
            });
        }
    }

    async loadMashupData(mashupType) {
        console.log('Loading mashup data for:', mashupType); // Debug log
        this.showLoading();
        
        try {
            const response = await fetch(`/api/mashup/${mashupType}`);
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            const data = await response.json();
            console.log('Received data:', data); // Debug log
            this.renderDashboard(data, mashupType);
            
        } catch (error) {
            console.error('Error loading mashup data:', error);
            this.showError(`Failed to load ${mashupType} data. Please try again.`);
        }
    }

    showLoading() {
        document.querySelectorAll('.loading').forEach(loader => {
            loader.style.display = 'block';
        });
        
        // Hide charts while loading
        Object.values(this.charts).forEach(chart => {
            if (chart) chart.destroy();
        });
        this.charts = {};
    }

    hideLoading() {
        document.querySelectorAll('.loading').forEach(loader => {
            loader.style.display = 'none';
        });
    }

    renderDashboard(data, mashupType) {
        this.hideLoading();
        
        // Update correlation display
        this.updateCorrelationDisplay(data.correlation, data.insight);
        
        // Render charts based on mashup type
        if (mashupType === 'weather-food') {
            this.renderWeatherFoodCharts(data);
        } else if (mashupType === 'moon-food') {
            this.renderMoonFoodCharts(data);
        } else if (mashupType === 'weather-moon') {
            this.renderWeatherMoonCharts(data);
        }
    }

    updateCorrelationDisplay(correlation, insight) {
        const correlationValue = document.getElementById('correlation-value');
        const correlationStrength = document.getElementById('correlation-strength');
        const insightText = document.getElementById('insight-text');
        
        // Update correlation number
        correlationValue.querySelector('.correlation-number').textContent = correlation.toFixed(2);
        
        // Update strength indicator with more nuanced descriptions
        let strength, color;
        const absCorr = Math.abs(correlation);
        
        if (absCorr > 0.7) {
            strength = '🔥 Strong Pattern';
            color = 'linear-gradient(135deg, #4CAF50, #45a049)';
        } else if (absCorr > 0.5) {
            strength = '📊 Clear Trend';
            color = 'linear-gradient(135deg, #FF9800, #f57c00)';
        } else if (absCorr > 0.3) {
            strength = '🔍 Subtle Link';
            color = 'linear-gradient(135deg, #FFC107, #ffb300)';
        } else if (absCorr > 0.1) {
            strength = '🎲 Random Chaos';
            color = 'linear-gradient(135deg, #9E9E9E, #757575)';
        } else {
            strength = '🌀 Pure Mystery';
            color = 'linear-gradient(135deg, #673AB7, #5e35b1)';
        }
        
        correlationStrength.textContent = strength;
        correlationStrength.style.background = color;
        correlationStrength.style.color = 'white';
        correlationStrength.style.fontWeight = 'bold';
        
        // Update insight text with better formatting
        insightText.innerHTML = this.formatInsightText(insight);
    }

    formatInsightText(insight) {
        // Add some visual formatting to make insights more engaging
        let formatted = insight
            .replace(/🌡️|🎉|🏠|🥶|🔥|📈|🎲|❄️|☀️/g, '<span class="insight-emoji">$&</span>')
            .replace(/🌙|🌕|🌑|📈|📉|💡|🔮|🎭|🐺/g, '<span class="insight-emoji">$&</span>')
            .replace(/(\d+\.?\d*)(°C|\/100|points?)/g, '<strong class="insight-number">$1$2</strong>')
            .replace(/(correlation: -?\d+\.\d+)/g, '<em class="correlation-mention">$1</em>');
        
        return `<div class="insight-content">${formatted}</div>`;
    }

    renderWeatherFoodCharts(data) {
        // Update chart titles
        document.getElementById('chart1-title').textContent = '🌤️ Weather Data (Temperature)';
        document.getElementById('chart2-title').textContent = '🍕 Food Delivery Interest';
        
        // Prepare data
        const dates = data.weather.map(item => item.date);
        const temperatures = data.weather.map(item => item.temperature);
        const foodInterest = data.food.map(item => item.interest);
        
        // Chart 1: Weather
        this.charts.chart1 = this.createLineChart('chart1', {
            labels: dates,
            datasets: [{
                label: 'Temperature (°C)',
                data: temperatures,
                borderColor: '#FF6B6B',
                backgroundColor: 'rgba(255, 107, 107, 0.1)',
                tension: 0.4,
                fill: true
            }]
        });
        
        // Chart 2: Food Interest
        this.charts.chart2 = this.createLineChart('chart2', {
            labels: dates.slice(0, foodInterest.length),
            datasets: [{
                label: 'Search Interest',
                data: foodInterest,
                borderColor: '#4ECDC4',
                backgroundColor: 'rgba(78, 205, 196, 0.1)',
                tension: 0.4,
                fill: true
            }]
        });
        
        // Combined Chart
        this.charts.combined = this.createCombinedChart('combined-chart', {
            labels: dates.slice(0, Math.min(temperatures.length, foodInterest.length)),
            datasets: [
                {
                    label: 'Temperature (°C)',
                    data: temperatures.slice(0, foodInterest.length),
                    borderColor: '#FF6B6B',
                    backgroundColor: 'rgba(255, 107, 107, 0.1)',
                    yAxisID: 'y',
                    tension: 0.4
                },
                {
                    label: 'Food Interest',
                    data: foodInterest,
                    borderColor: '#4ECDC4',
                    backgroundColor: 'rgba(78, 205, 196, 0.1)',
                    yAxisID: 'y1',
                    tension: 0.4
                }
            ]
        });
    }

    renderMoonFoodCharts(data) {
        // Update chart titles
        document.getElementById('chart1-title').textContent = '🌙 Moon Phases (Illumination)';
        document.getElementById('chart2-title').textContent = '🍕 Food Delivery Interest';
        
        // Prepare data
        const dates = data.moon.map(item => item.date);
        const illumination = data.moon.map(item => item.illumination);
        const foodInterest = data.food.map(item => item.interest);
        
        // Chart 1: Moon Phases
        this.charts.chart1 = this.createLineChart('chart1', {
            labels: dates,
            datasets: [{
                label: 'Moon Illumination (%)',
                data: illumination,
                borderColor: '#FFD93D',
                backgroundColor: 'rgba(255, 217, 61, 0.1)',
                tension: 0.4,
                fill: true
            }]
        });
        
        // Chart 2: Food Interest
        this.charts.chart2 = this.createLineChart('chart2', {
            labels: dates.slice(0, foodInterest.length),
            datasets: [{
                label: 'Search Interest',
                data: foodInterest,
                borderColor: '#4ECDC4',
                backgroundColor: 'rgba(78, 205, 196, 0.1)',
                tension: 0.4,
                fill: true
            }]
        });
        
        // Combined Chart
        this.charts.combined = this.createCombinedChart('combined-chart', {
            labels: dates.slice(0, Math.min(illumination.length, foodInterest.length)),
            datasets: [
                {
                    label: 'Moon Illumination (%)',
                    data: illumination.slice(0, foodInterest.length),
                    borderColor: '#FFD93D',
                    backgroundColor: 'rgba(255, 217, 61, 0.1)',
                    yAxisID: 'y',
                    tension: 0.4
                },
                {
                    label: 'Food Interest',
                    data: foodInterest,
                    borderColor: '#4ECDC4',
                    backgroundColor: 'rgba(78, 205, 196, 0.1)',
                    yAxisID: 'y1',
                    tension: 0.4
                }
            ]
        });
    }

    renderWeatherMoonCharts(data) {
        // Update chart titles
        document.getElementById('chart1-title').textContent = '🌤️ Weather Data (Temperature)';
        document.getElementById('chart2-title').textContent = '🌙 Moon Phases (Illumination)';
        
        // Prepare data
        const dates = data.weather.map(item => item.date);
        const temperatures = data.weather.map(item => item.temperature);
        const illumination = data.moon.map(item => item.illumination);
        
        // Chart 1: Weather
        this.charts.chart1 = this.createLineChart('chart1', {
            labels: dates,
            datasets: [{
                label: 'Temperature (°C)',
                data: temperatures,
                borderColor: '#FF6B6B',
                backgroundColor: 'rgba(255, 107, 107, 0.1)',
                tension: 0.4,
                fill: true
            }]
        });
        
        // Chart 2: Moon Illumination
        this.charts.chart2 = this.createLineChart('chart2', {
            labels: dates.slice(0, illumination.length),
            datasets: [{
                label: 'Moon Illumination (%)',
                data: illumination,
                borderColor: '#FFD93D',
                backgroundColor: 'rgba(255, 217, 61, 0.1)',
                tension: 0.4,
                fill: true
            }]
        });
        
        // Combined Chart
        this.charts.combined = this.createCombinedChart('combined-chart', {
            labels: dates.slice(0, Math.min(temperatures.length, illumination.length)),
            datasets: [
                {
                    label: 'Temperature (°C)',
                    data: temperatures.slice(0, illumination.length),
                    borderColor: '#FF6B6B',
                    backgroundColor: 'rgba(255, 107, 107, 0.1)',
                    yAxisID: 'y',
                    tension: 0.4
                },
                {
                    label: 'Moon Illumination (%)',
                    data: illumination,
                    borderColor: '#FFD93D',
                    backgroundColor: 'rgba(255, 217, 61, 0.1)',
                    yAxisID: 'y1',
                    tension: 0.4
                }
            ]
        });
    }

    createLineChart(canvasId, data) {
        const ctx = document.getElementById(canvasId).getContext('2d');
        
        return new Chart(ctx, {
            type: 'line',
            data: data,
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: {
                            color: 'white',
                            font: {
                                size: 12
                            }
                        }
                    }
                },
                scales: {
                    x: {
                        ticks: {
                            color: 'rgba(255, 255, 255, 0.8)',
                            maxTicksLimit: 8
                        },
                        grid: {
                            color: 'rgba(255, 255, 255, 0.1)'
                        }
                    },
                    y: {
                        ticks: {
                            color: 'rgba(255, 255, 255, 0.8)'
                        },
                        grid: {
                            color: 'rgba(255, 255, 255, 0.1)'
                        }
                    }
                },
                interaction: {
                    intersect: false,
                    mode: 'index'
                }
            }
        });
    }

    createCombinedChart(canvasId, data) {
        const ctx = document.getElementById(canvasId).getContext('2d');
        
        return new Chart(ctx, {
            type: 'line',
            data: data,
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: {
                            color: 'white',
                            font: {
                                size: 14
                            }
                        }
                    },
                    title: {
                        display: true,
                        text: 'Combined Analysis - Dual Y-Axis',
                        color: 'white',
                        font: {
                            size: 16
                        }
                    }
                },
                scales: {
                    x: {
                        ticks: {
                            color: 'rgba(255, 255, 255, 0.8)',
                            maxTicksLimit: 10
                        },
                        grid: {
                            color: 'rgba(255, 255, 255, 0.1)'
                        }
                    },
                    y: {
                        type: 'linear',
                        display: true,
                        position: 'left',
                        ticks: {
                            color: 'rgba(255, 107, 107, 0.9)'
                        },
                        grid: {
                            color: 'rgba(255, 255, 255, 0.1)'
                        }
                    },
                    y1: {
                        type: 'linear',
                        display: true,
                        position: 'right',
                        ticks: {
                            color: 'rgba(78, 205, 196, 0.9)'
                        },
                        grid: {
                            drawOnChartArea: false
                        }
                    }
                },
                interaction: {
                    intersect: false,
                    mode: 'index'
                }
            }
        });
    }

    showError(message) {
        this.hideLoading();
        
        // Update insight text with error
        const insightText = document.getElementById('insight-text');
        if (insightText) {
            insightText.innerHTML = `<div class="error-message">❌ ${message}</div>`;
            insightText.style.background = 'rgba(244, 67, 54, 0.2)';
        }
        
        // Reset correlation display
        const correlationNumber = document.getElementById('correlation-value')?.querySelector('.correlation-number');
        const correlationStrength = document.getElementById('correlation-strength');
        
        if (correlationNumber) correlationNumber.textContent = '--';
        if (correlationStrength) {
            correlationStrength.textContent = 'Error loading data';
            correlationStrength.style.background = 'rgba(244, 67, 54, 0.6)';
        }
    }
}

// Initialize dashboard when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new DataMashupDashboard();
});