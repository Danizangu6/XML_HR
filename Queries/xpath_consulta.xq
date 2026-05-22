xquery version "3.1";

(: ============================================================
Consultas XPath sobre el documento hr.xml
   Archivo: xpath_consultas.xq
   ============================================================ :)

let $doc := doc("/db/human_resources/data/hr.xml")/recursos_humanos

return
<resultados_xpath>

  <consulta_1>
    <descripcion>Obtener los empleados que pertenecen al departamento Finance, relacionando employees con departments mediante department_id.</descripcion>
    <xpath>/recursos_humanos/employees/employee[department_id = /recursos_humanos/departments/department[department_name='Finance']/@department_id]</xpath>
    <resultado>
      {
        $doc/employees/employee[
          department_id = $doc/departments/department[department_name = "Finance"]/@department_id
        ]
      }
    </resultado>
  </consulta_1>

</resultados_xpath>

