from flask import Flask, render_template, request
from modules.metrics import calculate_metrics
from modules.visualization import plot_health_dashboard
from utils.file_io import save_data

app = Flask(__name__)


def parse_float(value, default=None):
    try:
        return float(value) if value != "" else default
    except (ValueError, TypeError):
        return default


def parse_int(value, default=None):
    try:
        return int(value) if value != "" else default
    except (ValueError, TypeError):
        return default


def interpret_overall_score(score):
    if score >= 85:
        return "Excellent ✅ Keep up the great habits!"
    elif score >= 70:
        return "Good 🙂 Some improvement possible."
    elif score >= 50:
        return "Moderate ⚠️ Focus on key habits."
    else:
        return "Poor ❌ Major lifestyle improvements recommended."


def build_data_from_form(form):
    return {
        'Age': parse_int(form.get('Age')),
        'Gender': form.get('Gender', '').capitalize(),
        'Height_cm': parse_float(form.get('Height_cm')),
        'Weight_kg': parse_float(form.get('Weight_kg')),
        'Waist_cm': parse_float(form.get('Waist_cm')),
        'Systolic_BP': parse_int(form.get('Systolic_BP')),
        'Diastolic_BP': parse_int(form.get('Diastolic_BP')),
        'Resting_Heart_Rate': parse_int(form.get('Resting_Heart_Rate')),
        'HDL_mg_dl': parse_float(form.get('HDL_mg_dl')),
        'LDL_mg_dl': parse_float(form.get('LDL_mg_dl')),
        'Triglycerides_mg_dl': parse_float(form.get('Triglycerides_mg_dl')),
        'Fasting_Glucose_mg_dl': parse_float(form.get('Fasting_Glucose_mg_dl')),
        'HbA1c_percent': parse_float(form.get('HbA1c_percent')),
        'Sleep_hours': parse_float(form.get('Sleep_hours')),
        'Physical_activity_min': parse_int(form.get('Physical_activity_min')),
        'Cigarettes': parse_int(form.get('Cigarettes')),
        'Alcohol_drinks': parse_float(form.get('Alcohol_drinks')),
        'Fruits': parse_float(form.get('Fruits')),
        'Vegetables': parse_float(form.get('Vegetables')),
        'Water_glasses': parse_float(form.get('Water_glasses')),
        'Screen_hours': parse_float(form.get('Screen_hours')),
        'Stress_level': parse_float(form.get('Stress_level')),
        'Social_interactions': parse_int(form.get('Social_interactions')),
        'Occupation_type': form.get('Occupation_type', ''),
        'Diet_type': form.get('Diet_type', ''),
        'Caffeine_cups_per_day': parse_float(form.get('Caffeine_cups_per_day')),
        'Sunlight_exposure_min_per_day': parse_int(form.get('Sunlight_exposure_min_per_day')),
        'Sleep_consistency': parse_int(form.get('Sleep_consistency')),
        'Perceived_health_score': parse_int(form.get('Perceived_health_score')),
        'Days_logged': 1,
    }


@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')


@app.route('/report', methods=['POST'])
def report():
    data = build_data_from_form(request.form)
    metrics = calculate_metrics(data)
    figure = plot_health_dashboard(data, metrics)
    plot_html = figure.to_html(full_html=False, include_plotlyjs='cdn')

    save_data(data, metrics)

    return render_template(
        'report.html',
        data=data,
        metrics=metrics,
        plot_html=plot_html,
        interpretation=interpret_overall_score(metrics.get('Lifestyle_score', 0))
    )


if __name__ == '__main__':
    app.run(debug=True, port=5000)
