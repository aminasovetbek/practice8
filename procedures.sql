-- 1. Upsert: если контакт есть — обновить, если нет — добавить
CREATE OR REPLACE PROCEDURE upsert_contact(p_first VARCHAR, p_last VARCHAR, p_phone VARCHAR)
LANGUAGE plpgsql AS $$
BEGIN
    IF EXISTS (SELECT 1 FROM phonebook WHERE first_name = p_first) THEN
        UPDATE phonebook SET phone = p_phone, last_name = p_last
        WHERE first_name = p_first;
    ELSE
        INSERT INTO phonebook (first_name, last_name, phone)
        VALUES (p_first, p_last, p_phone);
    END IF;
END;
$$;


-- 2. Добавить много контактов сразу с проверкой телефона
CREATE OR REPLACE PROCEDURE bulk_insert(p_names VARCHAR[], p_phones VARCHAR[])
LANGUAGE plpgsql AS $$
DECLARE
    i INT;
    invalid_data TEXT := '';
BEGIN
    FOR i IN 1 .. array_length(p_names, 1) LOOP
        -- Проверка: телефон должен начинаться с + и содержать только цифры после
        IF p_phones[i] ~ '^\+[0-9]+$' THEN
            CALL upsert_contact(p_names[i], '', p_phones[i]);
        ELSE
            invalid_data := invalid_data || p_names[i] || ' - ' || p_phones[i] || '; ';
        END IF;
    END LOOP;

    IF invalid_data <> '' THEN
        RAISE NOTICE 'Некорректные данные: %', invalid_data;
    END IF;
END;
$$;


-- 3. Удалить по имени или телефону
CREATE OR REPLACE PROCEDURE delete_contact(p_first VARCHAR, p_phone VARCHAR)
LANGUAGE plpgsql AS $$
BEGIN
    DELETE FROM phonebook
    WHERE first_name = p_first OR phone = p_phone;
END;
$$;
