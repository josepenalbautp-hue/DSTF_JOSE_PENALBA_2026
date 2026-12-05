;; DSTF — Verificacion y seleccion de handles REV02
;; SOLO LECTURA: no crea, borra, mueve, cambia capas ni guarda entidades.
;; Solo funciona en la copia MCP_TEST.dwg de la carpeta sandbox.
;; Los handles proceden del DXF de auditoria y deben coincidir con el DWG activo.

(defun dstf:authorized-dwg-p ()
  (and
    (= (strcase (getvar "DWGNAME")) "MCP_TEST.DWG")
    (= (strcase (getvar "DWGPREFIX")) (strcase "C:\\Users\\josep\\Downloads\\ELECTROMECÁNICA\\SEMESTRE 2 2026\\thermal and fluid design\\DSTF_JOSE_PENALBA_2026\\01_CAD\\99_MCP_SANDBOX\\"))
  )
)

(defun dstf:handles-for (floor)
  (cond
    ((= floor "GROUND") '("2EFC" "2F2B" "2F2C" "2F0D" "2F36" "2F4C" "2F49" "2F53" "2F4D" "2F52" "2F37" "2F40" "331F" "330D"))
    ((= floor "FIRST") '("302B" "302C" "3080" "307F" "308F" "308E" "309A" "3099" "30A6" "30A5" "3098" "304A" "2C83"))
    ((= floor "SECOND") '("30EA" "30EB" "30F6" "30F0" "30EF" "30F3" "30AB" "30AC" "30B0" "30B1" "30BA" "30BB" "30BF" "30C0" "30CC" "30CD" "30CE" "30DC" "30DD" "30DF" "30E0"))
    ((= floor "THIRD") '("35A4" "35A5" "35B0" "35AA" "35A9" "35AD" "3565" "3566" "356A" "356B" "3574" "3575" "3579" "357A" "3586" "3587" "3588" "3596" "3597" "3599" "359A"))
;; Floor groups end above; do not change the source drawing.
    (T nil)
  )
)

(defun dstf:check-floor (floor / hs found h)
  (setq hs (dstf:handles-for floor) found 0)
  (foreach h hs
    (if (handent h) (setq found (1+ found)))
  )
  (prompt (strcat "\n" floor ": " (itoa found) "/" (itoa (length hs)) " handles encontrados."))
  (list found (length hs))
)

(defun dstf:select-floor (floor / hs ss found h en)
  (if (not (dstf:authorized-dwg-p))
    (prompt "\nABORTADO: abra exactamente MCP_TEST.dwg desde 01_CAD/99_MCP_SANDBOX.")
    (progn
      (setq hs (dstf:handles-for floor) ss (ssadd) found 0)
      (foreach h hs
        (if (setq en (handent h))
          (progn (ssadd en ss) (setq found (1+ found)))
        )
      )
      (if (> found 0) (sssetfirst nil ss) (sssetfirst nil nil))
      (prompt (strcat "\n" floor ": seleccionados " (itoa found) " de " (itoa (length hs)) ". Dibujo sin modificaciones."))
    )
  )
  (princ)
)

(defun c:DSTFVERIFICAR ()
  (if (not (dstf:authorized-dwg-p))
    (prompt "\nABORTADO: abra exactamente MCP_TEST.dwg desde 01_CAD/99_MCP_SANDBOX.")
    (progn
      (prompt "\nDSTF REV02 — verificacion de handles (solo lectura)")
      (dstf:check-floor "GROUND")
      (dstf:check-floor "FIRST")
      (dstf:check-floor "SECOND")
      (dstf:check-floor "THIRD")
      (prompt "\nTotal esperado: 69 handles; 64 contables + 5 condicionales.")
    )
  )
  (princ)
)

(defun c:DSTFSEL_BAJA () (dstf:select-floor "GROUND"))
(defun c:DSTFSEL_PRIMERO () (dstf:select-floor "FIRST"))
(defun c:DSTFSEL_SEGUNDO () (dstf:select-floor "SECOND"))
(defun c:DSTFSEL_TERCERO () (dstf:select-floor "THIRD"))
(defun c:DSTFQUITARSEL () (sssetfirst nil nil) (prompt "\nSeleccion eliminada; dibujo sin cambios.") (princ))

(prompt "\nDSTF REV02 cargado. Ejecute DSTFVERIFICAR antes de seleccionar.")
(princ)
