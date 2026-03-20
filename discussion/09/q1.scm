; 判断是否存在 n 个互不相同的完全平方数，加起来等于 total

    (define (fit total n)
        (define (f total n k)
            (if (and (= n 0) (= total 0))
                #t
                (if (< total (* k k))
                    #f
                    (or (f total n (+ k 1)) (f (- total (* k k)) (- n 1) (+ k 1)))
            )))
        (f total n 1))

    (display (fit 10 2))  ; 应输出 #t
    (display (fit 9 1))   ; #t
    (display (fit 9 2))   ; #f
    (display (fit 9 3))   ; #f
    (display (fit 25 1))  ; #t
    (display (fit 25 2))  ; #t