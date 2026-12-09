(deffacts inference-context
    (task hypothesis-testing)
    (parameter scalar)
    (estimator asymptotically-normal)
    (standard-error consistent)
    (standard-error positive)
    )


(defrule wald-applicability
    (task hypothesis-testing)
    (parameter scalar)
    (estimator asymptotically-normal)
    (standard-error consistent)
    (standard-error positive)
    =>
    (assert (applicable-method wald))
)