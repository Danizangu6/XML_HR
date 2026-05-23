from pathlib import Path
from flask import Flask, render_template
from lxml import etree

app = Flask(__name__)

# =========================
# RUTAS
# =========================

BASE_DIR = Path(__file__).resolve().parent

XML_PATH = BASE_DIR / "data" / "hr.xml"
XSD_PATH = BASE_DIR / "schemas" / "hr.xsd"


# =========================
# CARGAR XML
# =========================

def cargar_xml():
    return etree.parse(str(XML_PATH))


# =========================
# INICIO
# =========================

@app.route("/")
def index():
    return render_template("index.html")


# =========================
# VALIDACIÓN XSD
# =========================

@app.route("/validacion")
def validacion():

    try:
        xml_doc = cargar_xml()
        xsd_doc = etree.parse(str(XSD_PATH))

        schema = etree.XMLSchema(xsd_doc)

        es_valido = schema.validate(xml_doc)

        errores = [str(error) for error in schema.error_log]

        return render_template(
            "validacion.html",
            es_valido=es_valido,
            errores=errores
        )

    except Exception as e:

        return render_template(
            "validacion.html",
            es_valido=False,
            errores=[str(e)]
        )


# =========================
# REGIONES
# =========================

@app.route("/regiones")
def regiones():

    xml_doc = cargar_xml()

    regiones = []

    for region in xml_doc.xpath("//region"):

        regiones.append({
            "region_id": region.get("region_id"),
            "region_name": region.findtext("region_name")
        })

    return render_template(
        "regiones.html",
        regiones=regiones
    )


# =========================
# PAÍSES
# =========================

@app.route("/paises")
def paises():

    xml_doc = cargar_xml()

    paises = []

    for country in xml_doc.xpath("//country"):

        paises.append({
            "country_id": country.get("country_id"),
            "country_name": country.findtext("country_name"),
            "region_id": country.findtext("region_id")
        })

    return render_template(
        "paises.html",
        paises=paises
    )


# =========================
# UBICACIONES
# =========================

@app.route("/ubicaciones")
def ubicaciones():

    xml_doc = cargar_xml()

    ubicaciones = []

    for location in xml_doc.xpath("//location"):

        ubicaciones.append({
            "location_id": location.get("location_id"),
            "street_address": location.findtext("street_address"),
            "postal_code": location.findtext("postal_code"),
            "city": location.findtext("city"),
            "country_id": location.findtext("country_id")
        })

    return render_template(
        "ubicaciones.html",
        ubicaciones=ubicaciones
    )


# =========================
# CARGOS
# =========================

@app.route("/cargos")
def cargos():

    xml_doc = cargar_xml()

    jobs = []

    for job in xml_doc.xpath("//job"):

        jobs.append({
            "job_id": job.get("job_id"),
            "job_title": job.findtext("job_title"),
            "min_salary": job.findtext("min_salary"),
            "max_salary": job.findtext("max_salary")
        })

    return render_template(
        "cargos.html",
        jobs=jobs
    )


# =========================
# DEPARTAMENTOS
# =========================

@app.route("/departamentos")
def departamentos():

    xml_doc = cargar_xml()

    departamentos = []

    for department in xml_doc.xpath("//department"):

        departamentos.append({
            "department_id": department.get("department_id"),
            "department_name": department.findtext("department_name"),
            "manager_id": department.findtext("manager_id"),
            "location_id": department.findtext("location_id")
        })

    return render_template(
        "departamentos.html",
        departamentos=departamentos
    )


# =========================
# EMPLEADOS
# =========================

@app.route("/empleados")
def empleados():

    xml_doc = cargar_xml()

    job_titles = {
        job.get("job_id"): job.findtext("job_title")
        for job in xml_doc.xpath("//job")
    }

    empleados = []

    for employee in xml_doc.xpath("//employee"):

        job_id = employee.findtext("job_id")

        empleados.append({
            "employee_id": employee.get("employee_id"),
            "first_name": employee.findtext("first_name"),
            "last_name": employee.findtext("last_name"),
            "email": employee.findtext("email"),
            "phone_number": employee.findtext("phone_number"),
            "hire_date": employee.findtext("hire_date"),
            "job_id": job_id,
            "job_title": job_titles.get(job_id, job_id),
            "salary": employee.findtext("salary"),
            "commission_pct": employee.findtext("commission_pct"),
            "manager_id": employee.findtext("manager_id"),
            "department_id": employee.findtext("department_id")
        })

    return render_template(
        "empleados.html",
        empleados=empleados
    )


# =========================
# HISTORIAL LABORAL
# =========================

@app.route("/historial")
def historial():

    xml_doc = cargar_xml()

    historial = []

    for history in xml_doc.xpath("//history"):

        historial.append({
            "employee_id": history.findtext("employee_id"),
            "start_date": history.findtext("start_date"),
            "end_date": history.findtext("end_date"),
            "job_id": history.findtext("job_id"),
            "department_id": history.findtext("department_id")
        })

    return render_template(
        "historial.html",
        historial=historial
    )


# =========================
# TODOS LOS DATOS
# =========================

@app.route("/datos")
def datos():

    xml_doc = cargar_xml()

    # =====================
    # REGIONES
    # =====================

    regiones = []

    for region in xml_doc.xpath("//region"):

        regiones.append({
            "region_id": region.get("region_id"),
            "region_name": region.findtext("region_name")
        })

    # =====================
    # PAISES
    # =====================

    paises = []

    for country in xml_doc.xpath("//country"):

        paises.append({
            "country_id": country.get("country_id"),
            "country_name": country.findtext("country_name"),
            "region_id": country.findtext("region_id")
        })

    # =====================
    # UBICACIONES
    # =====================

    ubicaciones = []

    for location in xml_doc.xpath("//location"):

        ubicaciones.append({
            "location_id": location.get("location_id"),
            "street_address": location.findtext("street_address"),
            "postal_code": location.findtext("postal_code"),
            "city": location.findtext("city"),
            "state_province": location.findtext("state_province"),
            "country_id": location.findtext("country_id")
        })

    # =====================
    # TRABAJOS
    # =====================

    trabajos = []

    for job in xml_doc.xpath("//job"):

        trabajos.append({
            "job_id": job.get("job_id"),
            "job_title": job.findtext("job_title"),
            "min_salary": job.findtext("min_salary"),
            "max_salary": job.findtext("max_salary")
        })

    # =====================
    # DEPARTAMENTOS
    # =====================

    departamentos = []

    for department in xml_doc.xpath("//department"):

        departamentos.append({
            "department_id": department.get("department_id"),
            "department_name": department.findtext("department_name"),
            "manager_id": department.findtext("manager_id"),
            "location_id": department.findtext("location_id")
        })

    # =====================
    # EMPLEADOS
    # =====================

    empleados = []

    for employee in xml_doc.xpath("//employee"):

        empleados.append({
            "employee_id": employee.get("employee_id"),
            "first_name": employee.findtext("first_name"),
            "last_name": employee.findtext("last_name"),
            "email": employee.findtext("email"),
            "phone_number": employee.findtext("phone_number"),
            "hire_date": employee.findtext("hire_date"),
            "job_id": employee.findtext("job_id"),
            "salary": employee.findtext("salary"),
            "commission_pct": employee.findtext("commission_pct"),
            "manager_id": employee.findtext("manager_id"),
            "department_id": employee.findtext("department_id")
        })

    # =====================
    # HISTORIAL
    # =====================

    historial = []

    for history in xml_doc.xpath("//history"):

        historial.append({
            "employee_id": history.findtext("employee_id"),
            "start_date": history.findtext("start_date"),
            "end_date": history.findtext("end_date"),
            "job_id": history.findtext("job_id"),
            "department_id": history.findtext("department_id")
        })

    return render_template(
        "datos.html",
        regiones=regiones,
        paises=paises,
        ubicaciones=ubicaciones,
        trabajos=trabajos,
        departamentos=departamentos,
        empleados=empleados,
        historial=historial
    )

# =========================
# CONSULTAS XPATH
# =========================

@app.route("/consultas")
def consultas():

    xml_doc = cargar_xml()

    # =====================
    # TOTALES
    # =====================

    total_regiones = len(xml_doc.xpath("//region"))
    total_paises = len(xml_doc.xpath("//country"))
    total_ubicaciones = len(xml_doc.xpath("//location"))
    total_jobs = len(xml_doc.xpath("//job"))
    total_departamentos = len(xml_doc.xpath("//department"))
    total_empleados = len(xml_doc.xpath("//employee"))
    total_historial = len(xml_doc.xpath("//history"))

    # =====================
    # CONSULTA 1
    # PAÍSES DE LA REGIÓN 1
    # =====================

    paises_region_1 = []

    for country in xml_doc.xpath("//country[region_id='1']"):

        paises_region_1.append({
            "country_id": country.get("country_id"),
            "country_name": country.findtext("country_name")
        })

    # =====================
    # CONSULTA 2
    # EMPLEADOS DEL DEPTO 60
    # =====================

    empleados_departamento_60 = []

    for empleado in xml_doc.xpath("//employee[department_id='60']"):

        empleados_departamento_60.append({
            "employee_id": empleado.get("employee_id"),
            "nombre": empleado.findtext("first_name"),
            "apellido": empleado.findtext("last_name"),
            "salario": empleado.findtext("salary"),
            "job_id": empleado.findtext("job_id")
        })

    # =====================
    # CONSULTA 3
    # EMPLEADOS SALARIO > 10000
    # =====================

    empleados_salario_alto = []

    for empleado in xml_doc.xpath("//employee[number(salary) > 10000]"):

        empleados_salario_alto.append({
            "employee_id": empleado.get("employee_id"),
            "nombre": empleado.findtext("first_name"),
            "apellido": empleado.findtext("last_name"),
            "salario": empleado.findtext("salary")
        })

    # =====================
    # CONSULTA 4
    # DEPARTAMENTOS EN LOCATION 1700
    # =====================

    departamentos_location_1700 = []

    for dept in xml_doc.xpath("//department[location_id='1700']"):

        departamentos_location_1700.append({
            "department_id": dept.get("department_id"),
            "department_name": dept.findtext("department_name")
        })

    # =====================
    # CONSULTA 5
    # CARGOS CON MAX SALARY > 15000
    # =====================

    jobs_salario_alto = []

    for job in xml_doc.xpath("//job[number(max_salary) > 15000]"):

        jobs_salario_alto.append({
            "job_id": job.get("job_id"),
            "job_title": job.findtext("job_title"),
            "max_salary": job.findtext("max_salary")
        })

    return render_template(
        "consultas.html",

        total_regiones=total_regiones,
        total_paises=total_paises,
        total_ubicaciones=total_ubicaciones,
        total_jobs=total_jobs,
        total_departamentos=total_departamentos,
        total_empleados=total_empleados,
        total_historial=total_historial,

        paises_region_1=paises_region_1,
        empleados_departamento_60=empleados_departamento_60,
        empleados_salario_alto=empleados_salario_alto,
        departamentos_location_1700=departamentos_location_1700,
        jobs_salario_alto=jobs_salario_alto
    )


# =========================
# EJECUCIÓN
# =========================

if __name__ == "__main__":
    app.run(debug=True)