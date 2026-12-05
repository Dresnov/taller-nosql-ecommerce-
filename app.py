import streamlit as st
import joblib
import pandas as pd

# Configuración de la página
st.set_page_config(page_title='Predictor E-Commerce', page_icon='🛒', layout='centered')

# Cargar modelo y pre-procesamiento
artifact = joblib.load('modelo_taller.joblib')
model = artifact['model']
scaler = artifact['scaler']
encoder_columns = artifact['encoder_columns']
target_column = artifact['target_column']

st.title('🛒 Predictor Inteligente del Estado de Órdenes')
st.caption('Modelo supervisado entrenado con datos de MongoDB Atlas (ecommerce_taller.ordenes)')
st.write('Ingresa las características de la orden (usa 0 o 1 para las variables categóricas codificadas):')

# Inputs organizados dentro de un formulario
with st.form('form_prediccion'):
    input_data = {}
    for col in encoder_columns:
        if col == target_column:
            continue
        input_data[col] = st.number_input(f'{col}', value=0.0)
    submitted = st.form_submit_button('Predecir Estado y Probabilidades')

if submitted:
    try:
        df_input = pd.DataFrame([input_data])
        num_cols = [c for c in getattr(scaler, 'feature_names_in_', []) if c in df_input.columns]
        if num_cols:
            df_input[num_cols] = scaler.transform(df_input[num_cols])

        pred = model.predict(df_input)
        st.success(f'Estado predicho de la orden: **{pred[0]}**')

        # Mostrar probabilidades por clase si el modelo soporta predict_proba
        if hasattr(model, 'predict_proba'):
            probs = model.predict_proba(df_input)[0]
            df_probs = pd.DataFrame({
                'Estado': model.classes_,
                'Probabilidad (%)': (probs * 100).round(2)
            }).sort_values('Probabilidad (%)', ascending=False)

            st.subheader('Probabilidades por Clase')
            st.dataframe(df_probs, use_container_width=True, hide_index=True)
            st.bar_chart(df_probs.set_index('Estado'))
    except Exception as e:
        st.error(f'Error al predecir: {e}')
