 (define with-list
        (list
            (list 'a 'b) 'c 'd (list 'e)
        )
    )
     (draw with-list)  ; 取消注释此行以绘制 with-list
(define with-quote
        '(
            (a b) c d (e)
        )

    )
(draw with-quote)  ; 取消注释此行以绘制 with-quote
  (define first
    (cons 'a (cons 'b nil)))
(define with-cons
        (cons
             first (cons 'c (cons 'd (cons (cons 'e nil) nil)))
        )
    )
 (draw with-cons)  ; 取消注释此行以绘制 with-cons