(define (over-or-under num1 num2) 
    (cond 
          ((< num1 num2)
              -1)
          ((= num1 num2)
              0)
          (else
              1)))

(define (make-adder num) 
    (define (f inc)
        (+ num inc))
    f)
    

(define (composed f g) 
    (define (h x)
        (f (g x)))
    h)

(define (repeat f n) 
    (define (g x)
        (if (= n 1)
            (f x)
            ((composed (repeat f (- n 1)) f) x)))
    g)

(define (max a b)
  (if (> a b)
      a
      b))

(define (min a b)
  (if (> a b)
      b
      a))

(define (gcd a b) 
    (let(
            (c (max a b))
            (d (min a b))
            )
        (if (zero? (modulo c d))
            d
            (gcd c (modulo c d)))))
