/* ============================================================
   PHDME Portfolio — Main JavaScript
   Loads pre-generated JSON data and renders Plotly charts.
   ============================================================ */

document.addEventListener('DOMContentLoaded', function () {

    // --- Syntax highlighting ---
    hljs.highlightAll();

    // --- Smooth scroll for nav links ---
    document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
        anchor.addEventListener('click', function (e) {
            var target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // --- Active nav state on scroll ---
    var sections = document.querySelectorAll('section[id]');
    window.addEventListener('scroll', function () {
        var scrollY = window.scrollY + 100;
        sections.forEach(function (section) {
            var top = section.offsetTop;
            var height = section.offsetHeight;
            var id = section.getAttribute('id');
            var link = document.querySelector('.nav-link[href="#' + id + '"]');
            if (link) {
                if (scrollY >= top && scrollY < top + height) {
                    link.classList.add('active');
                } else {
                    link.classList.remove('active');
                }
            }
        });
    });

    // --- Plotly dark theme layout ---
    var darkLayout = {
        paper_bgcolor: '#1c2128',
        plot_bgcolor: '#0d1117',
        font: { color: '#e6edf3', size: 12 },
        margin: { t: 40, r: 20, b: 50, l: 60 },
        xaxis: { gridcolor: '#30363d', zerolinecolor: '#30363d' },
        yaxis: { gridcolor: '#30363d', zerolinecolor: '#30363d' }
    };

    var plotlyConfig = { responsive: true, displayModeBar: true, modeBarButtonsToRemove: ['lasso2d', 'select2d'] };

    // --- Load metrics data and render dashboard charts ---
    fetch('data/metrics.json')
        .then(function (res) { return res.json(); })
        .then(function (metrics) {
            renderKPIs(metrics);
            renderEnergyChart(metrics);
            renderTrainValidChart(metrics);
        })
        .catch(function (err) {
            console.error('Failed to load metrics.json:', err);
        });

    // --- Load heatmap data and render spatial charts ---
    fetch('data/heatmaps.json')
        .then(function (res) { return res.json(); })
        .then(function (heatmaps) {
            window._heatmapData = heatmaps;
            renderHeatmaps(heatmaps, 0);

            // Sample selector
            var selector = document.getElementById('sample-selector');
            if (selector) {
                selector.addEventListener('change', function () {
                    renderHeatmaps(heatmaps, parseInt(this.value));
                });
            }
        })
        .catch(function (err) {
            console.error('Failed to load heatmaps.json:', err);
        });

    // --- KPI rendering ---
    function renderKPIs(metrics) {
        setKPI('kpi-p-mse', metrics.train_p_mse_mean, 6);
        setKPI('kpi-q-mse', metrics.train_q_mse_mean, 6);
        setKPI('kpi-energy', metrics.train_p_energy_mean, 4);
        setKPI('kpi-range', metrics.train_p_range_mean, 4);
    }

    function setKPI(id, value, decimals) {
        var el = document.getElementById(id);
        if (el && value !== undefined) {
            el.textContent = value.toFixed(decimals);
        }
    }

    // --- Energy distribution chart ---
    function renderEnergyChart(metrics) {
        var trainEnergy = metrics.train.map(function (d) { return d.p_energy; });
        var validEnergy = metrics.valid.map(function (d) { return d.p_energy; });

        var traces = [
            {
                y: trainEnergy,
                type: 'box',
                name: 'Train',
                marker: { color: '#58a6ff' },
                boxpoints: 'outliers'
            },
            {
                y: validEnergy,
                type: 'box',
                name: 'Valid',
                marker: { color: '#3fb950' },
                boxpoints: 'outliers'
            }
        ];

        var layout = Object.assign({}, darkLayout, {
            title: { text: 'Energy Distribution (du/dt)', font: { size: 14 } },
            yaxis: Object.assign({}, darkLayout.yaxis, { title: 'Mean Squared Energy' }),
            showlegend: true,
            legend: { x: 0.8, y: 1 }
        });

        Plotly.newPlot('chart-energy-dist', traces, layout, plotlyConfig);
    }

    // --- Train vs Validation MSE chart ---
    function renderTrainValidChart(metrics) {
        var trainIdx = metrics.train.map(function (d) { return d.sample_idx; });
        var trainPMSE = metrics.train.map(function (d) { return d.p_mse; });
        var validIdx = metrics.valid.map(function (d) { return d.sample_idx; });
        var validPMSE = metrics.valid.map(function (d) { return d.p_mse; });

        var traces = [
            {
                x: trainIdx,
                y: trainPMSE,
                mode: 'markers',
                type: 'scatter',
                name: 'Train p_MSE',
                marker: { color: '#58a6ff', size: 4, opacity: 0.7 }
            },
            {
                x: validIdx,
                y: validPMSE,
                mode: 'markers',
                type: 'scatter',
                name: 'Valid p_MSE',
                marker: { color: '#f85149', size: 4, opacity: 0.7 }
            }
        ];

        var layout = Object.assign({}, darkLayout, {
            title: { text: 'Train vs Validation: p_MSE by Sample', font: { size: 14 } },
            xaxis: Object.assign({}, darkLayout.xaxis, { title: 'Sample Index' }),
            yaxis: Object.assign({}, darkLayout.yaxis, { title: 'p_MSE' }),
            showlegend: true,
            legend: { x: 0.75, y: 1 }
        });

        Plotly.newPlot('chart-train-valid', traces, layout, plotlyConfig);
    }

    // --- Heatmap rendering ---
    function renderHeatmaps(heatmaps, sampleIdx) {
        var sample = heatmaps[sampleIdx];
        if (!sample) return;

        var pData = sample.channels.full_p.data;
        var qData = sample.channels.full_q.data;

        // Compute difference heatmap
        var diffData = pData.map(function (row, i) {
            return row.map(function (val, j) {
                return Math.abs(val - qData[i][j]);
            });
        });

        var heatmapLayout = function (title) {
            return Object.assign({}, darkLayout, {
                title: { text: title, font: { size: 13 } },
                xaxis: Object.assign({}, darkLayout.xaxis, { title: 'Time Step' }),
                yaxis: Object.assign({}, darkLayout.yaxis, { title: 'Spatial Position' })
            });
        };

        Plotly.newPlot('chart-heatmap-p', [{
            z: pData,
            type: 'heatmap',
            colorscale: 'RdBu',
            reversescale: true,
            colorbar: { title: 'Value', titleside: 'right' }
        }], heatmapLayout('du/dt Full Evolution (' + sample.filename + ')'), plotlyConfig);

        Plotly.newPlot('chart-heatmap-q', [{
            z: qData,
            type: 'heatmap',
            colorscale: 'RdBu',
            reversescale: true,
            colorbar: { title: 'Value', titleside: 'right' }
        }], heatmapLayout('du/dx Full Evolution (' + sample.filename + ')'), plotlyConfig);

        Plotly.newPlot('chart-heatmap-diff', [{
            z: diffData,
            type: 'heatmap',
            colorscale: 'Hot',
            reversescale: true,
            colorbar: { title: '|Diff|', titleside: 'right' }
        }], heatmapLayout('|du/dt - du/dx| Difference (' + sample.filename + ')'), plotlyConfig);
    }

});
