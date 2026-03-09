import React, { useState } from 'react';
import axios from 'axios';
import {
  Radar, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis,
  ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip as RechartsTooltip
} from 'recharts';
import './App.css';

function App() {
  const [formData, setFormData] = useState({
    Age: 35,
    MonthlyIncome: 5000,
    TotalWorkingYears: 10,
    YearsAtCompany: 5,
    DistanceFromHome: 10,
    EnvironmentSatisfaction: 3,
    JobSatisfaction: 3,
    JobLevel: 2,
    JobRole: 'Sales Executive',
    OverTime: 'No'
  });

  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const handleChange = (e) => {
    const { name, value } = e.target;
    const numericFields = ['Age', 'MonthlyIncome', 'TotalWorkingYears', 'YearsAtCompany', 'DistanceFromHome', 'EnvironmentSatisfaction', 'JobSatisfaction', 'JobLevel'];

    setFormData({
      ...formData,
      [name]: numericFields.includes(name) ? Number(value) : value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setResult(null);
    try {
      const response = await axios.post('http://localhost:8000/predict', formData);
      setResult(response.data);
    } catch (error) {
      console.error(error);
      alert('Error predicting attrition. Check console for details. Make sure values meet requirements (e.g. Age >= 18).');
    } finally {
      setLoading(false);
    }
  };

  const getRiskColor = (probString) => {
    const prob = parseFloat(probString);
    if (prob > 60) return 'var(--danger)';
    if (prob > 30) return 'var(--warning)';
    return 'var(--success)';
  };

  return (
    <div className="app-container">
      <header className="header">
        <h1>Prediction System</h1>
        <p>Advanced AI Attrition & Retention Dashboard</p>
      </header>

      <main className="main-content">
        <section className="form-section glass-card">
          <form onSubmit={handleSubmit}>

            <h2 className="form-category-title">Core Employee Inputs (Optimized)</h2>
            <div className="form-grid">
              <div className="input-group">
                <label>Age</label>
                <input type="number" name="Age" value={formData.Age} onChange={handleChange} className="premium-input" min="18" max="100" />
              </div>
              <div className="input-group">
                <label>Monthly Income ($)</label>
                <input type="number" name="MonthlyIncome" value={formData.MonthlyIncome} onChange={handleChange} className="premium-input" min="1000" />
              </div>
              <div className="input-group">
                <label>Total Working Years</label>
                <input type="number" name="TotalWorkingYears" value={formData.TotalWorkingYears} onChange={handleChange} className="premium-input" min="0" />
              </div>
              <div className="input-group">
                <label>Years At Company</label>
                <input type="number" name="YearsAtCompany" value={formData.YearsAtCompany} onChange={handleChange} className="premium-input" min="0" />
              </div>
              <div className="input-group">
                <label>Distance From Home (miles)</label>
                <input type="number" name="DistanceFromHome" value={formData.DistanceFromHome} onChange={handleChange} className="premium-input" min="0" />
              </div>
              <div className="input-group">
                <label>Job Level (1-5)</label>
                <input type="number" name="JobLevel" value={formData.JobLevel} onChange={handleChange} className="premium-input" min="1" max="5" />
              </div>
              <div className="input-group">
                <label>Environment Satisfaction (1-4)</label>
                <input type="number" name="EnvironmentSatisfaction" value={formData.EnvironmentSatisfaction} onChange={handleChange} className="premium-input" min="1" max="4" />
              </div>
              <div className="input-group">
                <label>Job Satisfaction (1-4)</label>
                <input type="number" name="JobSatisfaction" value={formData.JobSatisfaction} onChange={handleChange} className="premium-input" min="1" max="4" />
              </div>
              <div className="input-group">
                <label>Job Role</label>
                <select name="JobRole" value={formData.JobRole} onChange={handleChange} className="premium-input">
                  <option value="Sales Executive">Sales Executive</option>
                  <option value="Research Scientist">Research Scientist</option>
                  <option value="Laboratory Technician">Laboratory Technician</option>
                  <option value="Manufacturing Director">Manufacturing Director</option>
                  <option value="Healthcare Representative">Healthcare Representative</option>
                  <option value="Manager">Manager</option>
                  <option value="Sales Representative">Sales Representative</option>
                  <option value="Research Director">Research Director</option>
                  <option value="Human Resources">Human Resources</option>
                </select>
              </div>
              <div className="input-group">
                <label>OverTime</label>
                <select name="OverTime" value={formData.OverTime} onChange={handleChange} className="premium-input">
                  <option value="Yes">Yes</option>
                  <option value="No">No</option>
                </select>
              </div>
            </div>

            <button type="submit" className="submit-btn" disabled={loading}>
              {loading ? <div className="spinner"></div> : "Analyze Attrition Risk"}
            </button>
          </form>
        </section>

        {result && (
          <section className="dashboard-section">
            <div className="glass-card risk-gauge-card">
              <h2 className="risk-label">Risk Dashboard</h2>
              <div className="gauge-circle" style={{
                '--percentage': `${parseFloat(result.probability)}%`,
                '--circle-color': getRiskColor(result.probability),
                color: getRiskColor(result.probability)
              }}>
                <span className="gauge-value">{Math.round(parseFloat(result.probability))}%</span>
              </div>
              <p className="risk-subtitle">
                Prediction: <strong style={{ color: result.attrition === 'Yes' ? 'var(--danger)' : 'var(--success)' }}>{result.attrition}</strong>
              </p>
            </div>

            {/* Recharts Data Visualization block */}
            {result.chart_data && (
              <div className="glass-card chart-card">
                <h3>Employee vs Company Average</h3>
                <div style={{ width: '100%', height: 260 }}>
                  <ResponsiveContainer>
                    <RadarChart cx="50%" cy="50%" outerRadius="70%" data={result.chart_data}>
                      <PolarGrid stroke="#e2e8f0" />
                      <PolarAngleAxis dataKey="subject" tick={{ fill: 'var(--text-muted)', fontSize: 12 }} />
                      <PolarRadiusAxis angle={30} domain={[0, 'dataMax']} tick={false} axisLine={false} />
                      <Radar name="Employee" dataKey="Employee" stroke="var(--primary)" fill="var(--primary)" fillOpacity={0.5} />
                      <Radar name="Company Avg" dataKey="Company Avg" stroke="#94a3b8" fill="#e2e8f0" fillOpacity={0.4} />
                      <RechartsTooltip />
                    </RadarChart>
                  </ResponsiveContainer>
                </div>
              </div>
            )}

            <div className="glass-card factors-card">
              <h3>Top Contributing Factors (XAI)</h3>

              {result.attrition === 'Yes' && (
                <div className="retention-alert">
                  <strong>High Risk of Attrition!</strong> See below for actionable retention strategies.
                </div>
              )}

              {result.top_factors && result.top_factors.map((factor, index) => (
                <div key={index} className="factor-item">
                  <div className="factor-header">
                    <span className="factor-name">{factor.feature}</span>
                    <span className="factor-value">{factor.value}</span>
                  </div>
                  {factor.strategy && (
                    <div className="strategy-text">
                      <strong>AI Suggestion:</strong> {factor.strategy}
                    </div>
                  )}
                </div>
              ))}

              {(!result.top_factors || result.top_factors.length === 0) && (
                <p style={{ color: 'var(--text-muted)' }}>No specific outstanding risk factors identified.</p>
              )}
            </div>
          </section>
        )}
      </main>
    </div>
  );
}

export default App;