xquery version "3.1";

(: ============================================================
   Punto 6 - Consultas XQuery sobre el documento hr.xml
   Archivo: xquery_consultas.xq
   ============================================================ :)

let $doc := doc("/db/human_resources/data/hr.xml")/recursos_humanos

return
<resultados_xquery>

  <consulta_1>
    <descripcion>
      Consulta que combina empleados con cargos mediante job_id.
    </descripcion>
    <resultado>
      {
        for $e in $doc/employees/employee
        let $j := $doc/jobs/job[@job_id = $e/job_id]
        return
          <empleado_cargo>
            <employee_id>{data($e/@employee_id)}</employee_id>
            <nombre>{data($e/first_name)} {data($e/last_name)}</nombre>
            <job_id>{data($e/job_id)}</job_id>
            <cargo>{data($j/job_title)}</cargo>
            <salario>{data($e/salary)}</salario>
          </empleado_cargo>
      }
    </resultado>
  </consulta_1>

  <consulta_2>
    <descripcion>
      Consulta que combina empleados con departamentos mediante department_id.
    </descripcion>
    <resultado>
      {
        for $e in $doc/employees/employee
        let $d := $doc/departments/department[@department_id = $e/department_id]
        return
          <empleado_departamento>
            <employee_id>{data($e/@employee_id)}</employee_id>
            <nombre>{data($e/first_name)} {data($e/last_name)}</nombre>
            <department_id>{data($e/department_id)}</department_id>
            <departamento>{data($d/department_name)}</departamento>
          </empleado_departamento>
      }
    </resultado>
  </consulta_2>

  <consulta_3>
    <descripcion>
      Consulta que filtra empleados con salario mayor a 10000 y muestra su cargo.
    </descripcion>
    <resultado>
      {
        for $e in $doc/employees/employee
        let $j := $doc/jobs/job[@job_id = $e/job_id]
        where xs:decimal($e/salary) > 10000
        order by xs:decimal($e/salary) descending
        return
          <empleado_salario_alto>
            <nombre>{data($e/first_name)} {data($e/last_name)}</nombre>
            <cargo>{data($j/job_title)}</cargo>
            <salario>{data($e/salary)}</salario>
          </empleado_salario_alto>
      }
    </resultado>
  </consulta_3>

  <consulta_4>
    <descripcion>
      Consulta que combina departamentos, ubicaciones y países.
    </descripcion>
    <resultado>
      {
        for $d in $doc/departments/department
        let $l := $doc/locations/location[@location_id = $d/location_id]
        let $c := $doc/countries/country[@country_id = $l/country_id]
        return
          <departamento_ubicacion>
            <departamento>{data($d/department_name)}</departamento>
            <ciudad>{data($l/city)}</ciudad>
            <pais>{data($c/country_name)}</pais>
          </departamento_ubicacion>
      }
    </resultado>
  </consulta_4>

  <consulta_5>
    <descripcion>
      Consulta que genera un resumen general de empleados por departamento.
    </descripcion>
    <resultado>
      {
        for $d in $doc/departments/department
        let $empleados := $doc/employees/employee[department_id = $d/@department_id]
        return
          <resumen_departamento>
            <departamento>{data($d/department_name)}</departamento>
            <cantidad_empleados>{count($empleados)}</cantidad_empleados>
          </resumen_departamento>
      }
    </resultado>
  </consulta_5>

</resultados_xquery>
