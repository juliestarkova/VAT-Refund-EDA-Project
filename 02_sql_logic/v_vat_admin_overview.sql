-- public.v_vat_admin_overview source

CREATE OR REPLACE VIEW public.v_vat_admin_overview
AS SELECT r.request_order_num,
    r.country,
    r.company_id,
    r.submission_date,
    r.tax_office_return_date,
    r.request_amount,
    r.amount_returned_tax_office,
    r.total_commission_vat,
        CASE
            WHEN r.request_currency::text = 'EUR'::text THEN r.request_amount
            ELSE round(r.request_amount / er.exchange_rate_to_eur, 2)
        END AS request_amount_eur,
        CASE
            WHEN r.country::text = 'PL'::text AND r.company_id::text = 'F_0173'::text AND (r.request_order_num = ANY (ARRAY[2000434, 2000819, 2100423, 2200129, 2200444, 2300209, 2300737, 2500686, 2500708])) OR r.country::text = 'CZ'::text AND (r.request_order_num = ANY (ARRAY[2000110, 2000377, 2100330, 2200071, 2300272])) THEN
            CASE
                WHEN r.request_amount > 0::numeric THEN round(r.amount_returned_tax_office / r.request_amount * 100::numeric, 2)
                ELSE 0::numeric
            END
            ELSE
            CASE
                WHEN
                CASE
                    WHEN r.request_currency::text = 'EUR'::text THEN r.request_amount
                    ELSE round(r.request_amount / er.exchange_rate_to_eur, 2)
                END > 0::numeric THEN round(r.amount_returned_tax_office /
                CASE
                    WHEN r.request_currency::text = 'EUR'::text THEN r.request_amount
                    ELSE round(r.request_amount / er.exchange_rate_to_eur, 2)
                END * 100::numeric, 2)
                ELSE 0::numeric
            END
        END AS success_rate_pct,
        CASE
            WHEN "left"(r.period_original::text, 5) = ANY (ARRAY['01-03'::text, '04-06'::text, '07-09'::text, '10-12'::text]) THEN 'Quarterly'::text
            WHEN "left"(r.period_original::text, 5) = ANY (ARRAY['01-06'::text, '07-12'::text]) THEN 'Half-year'::text
            WHEN "left"(r.period_original::text, 5) = '01-12'::text THEN 'Annual'::text
            ELSE 'Atypical'::text
        END AS request_type,
        CASE
            WHEN r.tax_office_return_date > r.submission_date THEN r.tax_office_return_date - r.submission_date
            ELSE NULL::integer
        END AS processing_days
   FROM requests r
     LEFT JOIN exchange_rates er ON r.request_currency::text = er.currency_code::text AND EXTRACT(year FROM r.submission_date) = er.rate_year::numeric AND EXTRACT(month FROM r.submission_date) = er.rate_month::numeric;