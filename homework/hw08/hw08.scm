(define (ascending? s) 
    (if (null? s)
        #t
        (let(
                (first (car s))
                (rest (cdr s))
                )
            (if (null? rest)
                #t
                (if (> first (car rest))
                    #f
                    (ascending? rest))))))

(define (my-filter pred s) 
    (if (null? s)
        s
        (let(
                (first (car s))
                (rest (cdr s))
                )
            (if (pred first)
                (append (list first) (my-filter pred rest))
                (my-filter pred rest)))))

(define (interleave lst1 lst2) 
    (cond 
          ((null? lst1)lst2)
          ((null? lst2)lst1)
          (else (append (list (car lst1) (car lst2)) (interleave (cdr lst1) (cdr lst2))))))

(define (no-repeats s) 
    (if (null? s)
        s
        (let(
                (ss (my-filter (lambda (a) (not (= (car s) a))) (cdr s)))
                )
            (append (list (car s)) (no-repeats ss)))))
