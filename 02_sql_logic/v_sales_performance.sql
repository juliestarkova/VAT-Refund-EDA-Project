-- public.v_sales_performance source

CREATE OR REPLACE VIEW public.v_sales_performance
AS SELECT c.salesperson_id,
    c.company_id,
    c.zip_code,
    r.country AS request_country,
    EXTRACT(year FROM r.submission_date) AS submission_year,
    sum(
        CASE
            WHEN r.request_currency::text = 'EUR'::text THEN r.request_amount
            ELSE round(r.request_amount / er.exchange_rate_to_eur, 2)
        END) AS total_approved_eur,
    count(r.request_order_num) AS number_of_requests
   FROM requests r
     JOIN customers c ON r.company_id::text = c.company_id::text
     LEFT JOIN exchange_rates er ON r.request_currency::text = er.currency_code::text AND EXTRACT(year FROM r.submission_date) = er.rate_year::numeric AND EXTRACT(month FROM r.submission_date) = er.rate_month::numeric
  GROUP BY c.salesperson_id, c.company_id, c.zip_code, r.country, (EXTRACT(year FROM r.submission_date));