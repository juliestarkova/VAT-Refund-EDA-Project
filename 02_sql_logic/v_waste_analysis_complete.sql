-- public.v_waste_analysis_complete source

CREATE OR REPLACE VIEW public.v_waste_analysis_complete
AS SELECT c.salesperson_id,
    d.company_id,
    d.country,
    EXTRACT(year FROM d.invoice_date) AS doc_year,
    count(d.doc_id) AS total_docs_received,
    count(
        CASE
            WHEN d.request_order_num IS NULL THEN 1
            ELSE NULL::integer
        END) AS unused_docs_count,
    round(count(
        CASE
            WHEN d.request_order_num IS NULL THEN 1
            ELSE NULL::integer
        END)::numeric * 100.0 / NULLIF(count(d.doc_id), 0)::numeric, 2) AS waste_percentage,
    round(count(
        CASE
            WHEN d.request_order_num IS NULL THEN 1
            ELSE NULL::integer
        END)::numeric * 2.0 / 60::numeric, 2) AS lost_hours,
    round(sum(
        CASE
            WHEN d.request_order_num IS NULL THEN
            CASE
                WHEN d.currency::text = 'EUR'::text THEN d.vat_amount_base
                ELSE d.vat_amount_base / er.exchange_rate_to_eur
            END
            ELSE 0::numeric
        END), 2) AS unused_vat_eur
   FROM docs d
     JOIN customers c ON d.company_id::text = c.company_id::text
     LEFT JOIN exchange_rates er ON d.currency::text = er.currency_code::text AND EXTRACT(year FROM d.invoice_date) = er.rate_year::numeric AND EXTRACT(month FROM d.invoice_date) = er.rate_month::numeric
  WHERE EXTRACT(year FROM d.invoice_date) < 2025::numeric
  GROUP BY c.salesperson_id, d.company_id, d.country, (EXTRACT(year FROM d.invoice_date));