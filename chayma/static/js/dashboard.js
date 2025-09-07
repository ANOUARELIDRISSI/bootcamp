// Global Trade Clustering Dashboard JavaScript

class Dashboard {
    constructor() {
        this.selectedCluster = null;
        this.selectedCountry = null;
        this.availableFeatures = [];
        this.clusteredData = null;
        
        this.init();
    }

    async init() {
        try {
            // Initialize event listeners
            this.setupEventListeners();
            
            // Load initial data
            await this.loadInitialData();
            
            // Setup animations
            this.setupAnimations();
            
            console.log('Dashboard initialized successfully');
        } catch (error) {
            console.error('Error initializing dashboard:', error);
            this.showError('Erreur lors de l\'initialisation du dashboard');
        }
    }

    setupEventListeners() {
        // Cluster selection
        const clusterSelect = document.getElementById('cluster-select');
        if (clusterSelect) {
            clusterSelect.addEventListener('change', (e) => {
                this.onClusterChange(e.target.value);
            });
        }

        // Feature selection
        const featureSelect = document.getElementById('feature-select');
        if (featureSelect) {
            featureSelect.addEventListener('change', (e) => {
                this.onFeatureChange(e.target.value);
            });
        }

        // Country selection
        const countrySelect = document.getElementById('country-select');
        if (countrySelect) {
            countrySelect.addEventListener('change', (e) => {
                this.onCountryChange(e.target.value);
            });
        }

        // Country search
        const searchBtn = document.getElementById('search-btn');
        const searchInput = document.getElementById('country-search-input');
        if (searchBtn && searchInput) {
            searchBtn.addEventListener('click', () => {
                this.searchCountry(searchInput.value);
            });
            
            searchInput.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    this.searchCountry(searchInput.value);
                }
            });
        }

        // Prediction functionality
        const predictBtn = document.getElementById('predict-btn');
        const predictionInput = document.getElementById('prediction-country-input');
        if (predictBtn && predictionInput) {
            predictBtn.addEventListener('click', () => {
                this.predictTrade(predictionInput.value);
            });
            
            predictionInput.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    this.predictTrade(predictionInput.value);
                }
            });
        }

        // Smooth scrolling for navigation
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });
    }

    async loadInitialData() {
        try {
            // Load cluster distribution
            await this.loadClusterDistribution();
            
            // Load available features
            await this.loadAvailableFeatures();
            
            // Load business analysis
            await this.loadBusinessAnalysis();
            
            // Load global statistics
            await this.loadGlobalStatistics();
            
            // Load initial cluster data
            const clusterSelect = document.getElementById('cluster-select');
            if (clusterSelect && clusterSelect.value) {
                await this.onClusterChange(clusterSelect.value);
            }
        } catch (error) {
            console.error('Error loading initial data:', error);
            this.showError('Erreur lors du chargement des données initiales');
        }
    }

    async loadClusterDistribution() {
        try {
            this.showLoading('distribution-loading');
            
            const response = await fetch('/api/cluster-distribution');
            if (!response.ok) throw new Error('Failed to load cluster distribution');
            
            const data = await response.json();
            
            if (data.error) {
                throw new Error(data.error);
            }

            // Plot the distribution chart
            const plotDiv = document.getElementById('cluster-distribution-chart');
            Plotly.newPlot(plotDiv, JSON.parse(data.plot).data, JSON.parse(data.plot).layout, {
                responsive: true,
                displayModeBar: false
            });

            this.hideLoading('distribution-loading');
            
        } catch (error) {
            console.error('Error loading cluster distribution:', error);
            this.hideLoading('distribution-loading');
            this.showError('Erreur lors du chargement de la distribution des clusters');
        }
    }

    async loadAvailableFeatures() {
        try {
            const response = await fetch('/api/available-features');
            if (!response.ok) throw new Error('Failed to load available features');
            
            const features = await response.json();
            
            if (Array.isArray(features)) {
                this.availableFeatures = features;
                this.populateFeatureSelect(features);
            }
        } catch (error) {
            console.error('Error loading available features:', error);
        }
    }

    populateFeatureSelect(features) {
        const featureSelect = document.getElementById('feature-select');
        if (!featureSelect) return;

        featureSelect.innerHTML = '';
        
        features.forEach(feature => {
            const option = document.createElement('option');
            option.value = feature;
            option.textContent = this.formatFeatureName(feature);
            featureSelect.appendChild(option);
        });

        // Load initial feature comparison
        if (features.length > 0) {
            this.onFeatureChange(features[0]);
        }
    }

    formatFeatureName(feature) {
        // Convert feature names to more readable format
        const nameMap = {
            'trade_usd_sum': 'Somme Commerce USD',
            'avg_annual_trade': 'Commerce Annuel Moyen',
            'trade_volatility': 'Volatilité Commerciale',
            'trade_consistency': 'Consistance Commerciale',
            'avg_weight': 'Poids Moyen',
            'weight_volatility': 'Volatilité du Poids',
            'trade_balance_ratio': 'Ratio Balance Commerciale'
        };
        
        return nameMap[feature] || feature.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase());
    }

    async onClusterChange(clusterName) {
        if (!clusterName) return;
        
        this.selectedCluster = clusterName;
        
        try {
            // Load cluster characteristics
            await this.loadClusterCharacteristics(clusterName);
            
            // Load countries in cluster
            await this.loadCountriesInCluster(clusterName);
            
            // Update cluster count
            this.updateClusterCount(clusterName);
            
        } catch (error) {
            console.error('Error loading cluster data:', error);
            this.showError('Erreur lors du chargement des données du cluster');
        }
    }

    async loadClusterCharacteristics(clusterName) {
        try {
            this.showLoading('radar-loading');
            
            const response = await fetch(`/api/cluster-characteristics/${clusterName}`);
            if (!response.ok) throw new Error('Failed to load cluster characteristics');
            
            const data = await response.json();
            
            if (data.error) {
                throw new Error(data.error);
            }

            // Plot the radar chart
            const plotDiv = document.getElementById('cluster-radar-chart');
            Plotly.newPlot(plotDiv, JSON.parse(data.plot).data, JSON.parse(data.plot).layout, {
                responsive: true,
                displayModeBar: false
            });

            this.hideLoading('radar-loading');
            
        } catch (error) {
            console.error('Error loading cluster characteristics:', error);
            this.hideLoading('radar-loading');
            this.showError('Erreur lors du chargement des caractéristiques du cluster');
        }
    }

    async onFeatureChange(feature) {
        if (!feature) return;
        
        try {
            await this.loadFeatureComparison(feature);
        } catch (error) {
            console.error('Error loading feature comparison:', error);
            this.showError('Erreur lors du chargement de la comparaison des caractéristiques');
        }
    }

    async loadFeatureComparison(feature) {
        try {
            this.showLoading('feature-loading');
            
            const response = await fetch(`/api/feature-comparison/${feature}`);
            if (!response.ok) throw new Error('Failed to load feature comparison');
            
            const data = await response.json();
            
            if (data.error) {
                throw new Error(data.error);
            }

            // Plot the comparison chart
            const plotDiv = document.getElementById('feature-comparison-chart');
            Plotly.newPlot(plotDiv, JSON.parse(data.plot).data, JSON.parse(data.plot).layout, {
                responsive: true,
                displayModeBar: false
            });

            this.hideLoading('feature-loading');
            
        } catch (error) {
            console.error('Error loading feature comparison:', error);
            this.hideLoading('feature-loading');
            this.showError('Erreur lors du chargement de la comparaison des caractéristiques');
        }
    }

    async loadCountriesInCluster(clusterName) {
        try {
            const response = await fetch(`/api/countries/${clusterName}`);
            if (!response.ok) throw new Error('Failed to load countries');
            
            const countries = await response.json();
            
            if (Array.isArray(countries)) {
                this.displayCountries(countries);
                this.populateCountrySelect(countries);
            }
        } catch (error) {
            console.error('Error loading countries:', error);
            this.showError('Erreur lors du chargement des pays');
        }
    }

    displayCountries(countries) {
        const grid = document.getElementById('countries-grid');
        if (!grid) return;

        if (countries.length === 0) {
            grid.innerHTML = '<div class="col-12 text-center"><p class="text-muted">Aucun pays trouvé dans ce cluster.</p></div>';
            return;
        }

        let html = '';
        countries.forEach((country, index) => {
            html += `
                <div class="col-lg-4 col-md-6 mb-3">
                    <div class="country-card fade-in" style="animation-delay: ${index * 0.1}s">
                        <h5>${country.name}</h5>
                        <div class="country-stat">
                            <span class="stat-label">Commerce Total:</span>
                            <span class="stat-value">$${this.formatNumber(country.total_trade)}</span>
                        </div>
                        <div class="country-stat">
                            <span class="stat-label">Commerce Annuel Moyen:</span>
                            <span class="stat-value">$${this.formatNumber(country.avg_annual_trade)}</span>
                        </div>
                        <div class="country-stat">
                            <span class="stat-label">Volatilité:</span>
                            <span class="stat-value">${country.trade_volatility.toFixed(2)}</span>
                        </div>
                    </div>
                </div>
            `;
        });

        grid.innerHTML = html;
    }

    populateCountrySelect(countries) {
        const countrySelect = document.getElementById('country-select');
        if (!countrySelect) return;

        countrySelect.innerHTML = '<option value="">Sélectionnez un pays...</option>';
        
        countries.forEach(country => {
            const option = document.createElement('option');
            option.value = country.name;
            option.textContent = country.name;
            countrySelect.appendChild(option);
        });
    }

    async onCountryChange(countryName) {
        if (!countryName) {
            this.hideCountryDetails();
            return;
        }
        
        this.selectedCountry = countryName;
        
        try {
            await this.loadCountryDetails(countryName);
            await this.loadCountryComparison(countryName);
        } catch (error) {
            console.error('Error loading country data:', error);
            this.showError('Erreur lors du chargement des données du pays');
        }
    }

    async loadCountryDetails(countryName) {
        try {
            const response = await fetch(`/api/country-details/${countryName}`);
            if (!response.ok) throw new Error('Failed to load country details');
            
            const country = await response.json();
            
            if (country.error) {
                throw new Error(country.error);
            }

            this.displayCountryDetails(country);
            
        } catch (error) {
            console.error('Error loading country details:', error);
            this.showError('Erreur lors du chargement des détails du pays');
        }
    }

    displayCountryDetails(country) {
        document.getElementById('country-cluster').textContent = country.cluster;
        document.getElementById('country-total-trade').textContent = `$${this.formatNumber(country.total_trade)}`;
        document.getElementById('country-avg-trade').textContent = `$${this.formatNumber(country.avg_annual_trade)}`;
        document.getElementById('country-volatility').textContent = country.trade_volatility.toFixed(2);
        
        document.getElementById('country-details').style.display = 'block';
    }

    async loadCountryComparison(countryName) {
        try {
            this.showLoading('comparison-loading');
            
            const response = await fetch(`/api/country-vs-cluster/${countryName}`);
            if (!response.ok) throw new Error('Failed to load country comparison');
            
            const data = await response.json();
            
            if (data.error) {
                throw new Error(data.error);
            }

            // Plot the comparison chart
            const plotDiv = document.getElementById('country-comparison-chart');
            Plotly.newPlot(plotDiv, JSON.parse(data.plot).data, JSON.parse(data.plot).layout, {
                responsive: true,
                displayModeBar: false
            });

            document.getElementById('country-comparison').style.display = 'block';
            this.hideLoading('comparison-loading');
            
        } catch (error) {
            console.error('Error loading country comparison:', error);
            this.hideLoading('comparison-loading');
            this.showError('Erreur lors du chargement de la comparaison du pays');
        }
    }

    hideCountryDetails() {
        document.getElementById('country-details').style.display = 'none';
        document.getElementById('country-comparison').style.display = 'none';
    }

    updateClusterCount(clusterName) {
        // This would need to be implemented based on the data structure
        // For now, we'll just show the cluster name
        const countElement = document.getElementById('selected-cluster-count');
        if (countElement) {
            countElement.textContent = clusterName;
        }
    }

    showLoading(loadingId) {
        const loadingElement = document.getElementById(loadingId);
        if (loadingElement) {
            loadingElement.style.display = 'flex';
        }
    }

    hideLoading(loadingId) {
        const loadingElement = document.getElementById(loadingId);
        if (loadingElement) {
            loadingElement.style.display = 'none';
        }
    }

    showError(message) {
        // Create a simple toast notification
        const toast = document.createElement('div');
        toast.className = 'alert alert-danger alert-dismissible fade show position-fixed';
        toast.style.top = '20px';
        toast.style.right = '20px';
        toast.style.zIndex = '9999';
        toast.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        
        document.body.appendChild(toast);
        
        // Auto-remove after 5 seconds
        setTimeout(() => {
            if (toast.parentNode) {
                toast.parentNode.removeChild(toast);
            }
        }, 5000);
    }

    formatNumber(num) {
        if (num >= 1e9) {
            return (num / 1e9).toFixed(1) + 'G';
        } else if (num >= 1e6) {
            return (num / 1e6).toFixed(1) + 'M';
        } else if (num >= 1e3) {
            return (num / 1e3).toFixed(1) + 'K';
        }
        return num.toLocaleString();
    }

    setupAnimations() {
        // Setup intersection observer for animations
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };

        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.style.opacity = '1';
                    entry.target.style.transform = 'translateY(0)';
                }
            });
        }, observerOptions);

        // Observe elements for animation
        document.querySelectorAll('.metric-card, .chart-container, .card').forEach(el => {
            el.style.opacity = '0';
            el.style.transform = 'translateY(20px)';
            el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
            observer.observe(el);
        });
    }

    // New methods for enhanced functionality
    async searchCountry(countryName) {
        if (!countryName.trim()) {
            this.showError('Veuillez entrer le nom d\'un pays');
            return;
        }

        try {
            const response = await fetch(`/api/search-country/${encodeURIComponent(countryName)}`);
            const data = await response.json();
            
            if (data.error) {
                this.showError(data.error);
                return;
            }

            this.displaySearchResults(data.matches);
        } catch (error) {
            console.error('Error searching country:', error);
            this.showError('Erreur lors de la recherche');
        }
    }

    displaySearchResults(matches) {
        const resultsDiv = document.getElementById('search-results');
        if (!resultsDiv) return;

        if (matches.length === 0) {
            resultsDiv.innerHTML = '<p class="text-center text-muted">Aucun pays trouvé</p>';
            resultsDiv.style.display = 'block';
            return;
        }

        let html = '<h5 class="mb-3">Résultats de recherche :</h5>';
        matches.forEach(country => {
            html += `
                <div class="search-result-card" onclick="window.dashboard.selectCountryFromSearch('${country.name}')">
                    <div class="search-result-badge">${country.cluster}</div>
                    <h5>${country.name}</h5>
                    <div class="row">
                        <div class="col-6">
                            <strong>Commerce Total:</strong> $${this.formatNumber(country.total_trade)}
                        </div>
                        <div class="col-6">
                            <strong>Volatilité:</strong> ${country.trade_volatility.toFixed(2)}
                        </div>
                    </div>
                </div>
            `;
        });

        resultsDiv.innerHTML = html;
        resultsDiv.style.display = 'block';
        
        // Scroll to results
        resultsDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    selectCountryFromSearch(countryName) {
        // Auto-select the country in the dropdown and load its details
        const countrySelect = document.getElementById('country-select');
        if (countrySelect) {
            // Find and select the option
            for (let option of countrySelect.options) {
                if (option.value === countryName) {
                    countrySelect.value = countryName;
                    this.onCountryChange(countryName);
                    break;
                }
            }
        }
        
        // Scroll to countries section
        const countriesSection = document.getElementById('countries');
        if (countriesSection) {
            countriesSection.scrollIntoView({ behavior: 'smooth' });
        }
    }

    async predictTrade(countryName) {
        if (!countryName.trim()) {
            this.showError('Veuillez entrer le nom d\'un pays');
            return;
        }

        try {
            const response = await fetch(`/api/predict-trade/${encodeURIComponent(countryName)}`);
            const data = await response.json();
            
            if (data.error) {
                this.showError(data.error);
                return;
            }

            this.displayPredictions(data);
        } catch (error) {
            console.error('Error predicting trade:', error);
            this.showError('Erreur lors de la prédiction');
        }
    }

    displayPredictions(predictions) {
        document.getElementById('pred-next-year').textContent = `$${this.formatNumber(predictions.predicted_next_year)}`;
        document.getElementById('pred-5-years').textContent = `$${this.formatNumber(predictions.predicted_5_years)}`;
        document.getElementById('pred-growth').textContent = `${(predictions.growth_rate * 100).toFixed(1)}%`;
        document.getElementById('pred-confidence').textContent = predictions.confidence;
        
        document.getElementById('prediction-results').style.display = 'block';
        
        // Show success message
        this.showSuccess(`Prédictions générées pour ${predictions.country}`);
    }

    async loadBusinessAnalysis() {
        try {
            const response = await fetch('/api/business-analysis');
            const data = await response.json();
            
            if (data.error) {
                throw new Error(data.error);
            }

            this.displayTopPerformers(data.top_performers);
            this.displayMarketOpportunities(data.market_opportunities);
            this.displayBusinessInsights(data);
            
        } catch (error) {
            console.error('Error loading business analysis:', error);
            this.showError('Erreur lors du chargement de l\'analyse business');
        }
    }

    displayTopPerformers(performers) {
        const container = document.getElementById('top-performers');
        if (!container) return;

        let html = '';
        Object.entries(performers).forEach(([cluster, data]) => {
            html += `
                <div class="business-card">
                    <h6>${cluster}</h6>
                    <p><strong>${data.country}</strong></p>
                    <p>Volume: $${this.formatNumber(data.trade_volume)}</p>
                    <p>Part du cluster: ${data.percentage_of_cluster.toFixed(1)}%</p>
                </div>
            `;
        });
        
        container.innerHTML = html;
    }

    displayMarketOpportunities(opportunities) {
        const container = document.getElementById('market-opportunities');
        if (!container) return;

        let html = '';
        opportunities.forEach(opp => {
            const riskClass = opp.risk_level.toLowerCase().replace(' ', '-');
            html += `
                <div class="business-card">
                    <h6>${opp.cluster}</h6>
                    <span class="risk-badge risk-${riskClass}">${opp.risk_level}</span>
                    <p class="mt-2">${opp.recommendation}</p>
                    <small>
                        <strong>Volume moyen:</strong> $${this.formatNumber(opp.avg_trade_volume)}<br>
                        <strong>Pays:</strong> ${opp.countries_count}
                    </small>
                </div>
            `;
        });
        
        container.innerHTML = html;
    }

    displayBusinessInsights(data) {
        const container = document.getElementById('business-insights');
        if (!container) return;

        const overview = data.overview;
        html = `
            <div class="stat-grid">
                <div class="stat-item">
                    <div class="stat-value">${overview.total_countries}</div>
                    <div class="stat-label">Pays Analysés</div>
                </div>
                <div class="stat-item">
                    <div class="stat-value">$${this.formatNumber(overview.total_trade_volume)}</div>
                    <div class="stat-label">Volume Commercial Total</div>
                </div>
                <div class="stat-item">
                    <div class="stat-value">$${this.formatNumber(overview.average_country_trade)}</div>
                    <div class="stat-label">Commerce Moyen par Pays</div>
                </div>
                <div class="stat-item">
                    <div class="stat-value">${overview.number_of_clusters}</div>
                    <div class="stat-label">Clusters Identifiés</div>
                </div>
            </div>
            <div class="text-center mt-3">
                <small class="text-muted">
                    <i class="fas fa-user-tie me-1"></i>
                    Analyse développée par <strong>${data.developer}</strong>
                </small>
            </div>
        `;
        
        container.innerHTML = html;
    }

    async loadGlobalStatistics() {
        try {
            const response = await fetch('/api/statistics');
            const data = await response.json();
            
            if (data.error) {
                throw new Error(data.error);
            }

            this.displayGlobalStatistics(data);
            
        } catch (error) {
            console.error('Error loading statistics:', error);
            this.showError('Erreur lors du chargement des statistiques');
        }
    }

    displayGlobalStatistics(stats) {
        const container = document.getElementById('global-stats');
        if (!container) return;

        const trade = stats.trade_statistics;
        const volatility = stats.volatility_analysis;
        
        const html = `
            <div class="stat-grid">
                <div class="stat-item">
                    <div class="stat-value">$${this.formatNumber(trade.total_global_trade)}</div>
                    <div class="stat-label">Commerce Global</div>
                </div>
                <div class="stat-item">
                    <div class="stat-value">${trade.max_trade_country.country}</div>
                    <div class="stat-label">Plus Grand Trader</div>
                </div>
                <div class="stat-item">
                    <div class="stat-value">${volatility.most_stable_country.country}</div>
                    <div class="stat-label">Plus Stable</div>
                </div>
                <div class="stat-item">
                    <div class="stat-value">${volatility.average_volatility.toFixed(2)}</div>
                    <div class="stat-label">Volatilité Moyenne</div>
                </div>
            </div>
            <div class="text-center mt-3">
                <small class="text-muted">
                    Données mises à jour • ${stats.developer_info.name}
                </small>
            </div>
        `;
        
        container.innerHTML = html;
    }

    showSuccess(message) {
        const toast = document.createElement('div');
        toast.className = 'alert alert-success alert-dismissible fade show position-fixed';
        toast.style.top = '20px';
        toast.style.right = '20px';
        toast.style.zIndex = '9999';
        toast.innerHTML = `
            <i class="fas fa-check-circle me-2"></i>${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        
        document.body.appendChild(toast);
        
        setTimeout(() => {
            if (toast.parentNode) {
                toast.parentNode.removeChild(toast);
            }
        }, 4000);
    }
}

// Initialize dashboard when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.dashboard = new Dashboard();
});

// Handle window resize for responsive charts
window.addEventListener('resize', () => {
    // Resize all plotly charts
    const charts = document.querySelectorAll('.plotly-chart');
    charts.forEach(chart => {
        if (chart.layout) {
            Plotly.Plots.resize(chart);
        }
    });
});
