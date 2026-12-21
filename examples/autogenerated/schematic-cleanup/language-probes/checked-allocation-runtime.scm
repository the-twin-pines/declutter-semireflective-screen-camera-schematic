(define schematic-allocation-refused (make-bytevector 0))

(define (schematic-guard-allocation allocate)
  (guard (condition [else schematic-allocation-refused])
    (allocate)))

(define (schematic-allocate-or-empty size)
  (schematic-guard-allocation (lambda () (make-bytevector size 0))))

(define (schematic-force-allocation-condition)
  (schematic-guard-allocation
    (lambda () (error 'schematic-allocation-probe "injected allocation failure"))))
