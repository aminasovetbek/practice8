-- 1. Поиск по имени, фамилии или телефону
CREATE OR REPLACE FUNCTION search_contacts(p text)
RETURNS TABLE(id INT, first_name VARCHAR, last_name VARCHAR, phone VARCHAR) AS $$
BEGIN
    RETURN QUERY
        SELECT pb.id, pb.first_name, pb.last_name, pb.phone
        FROM phonebook pb
        WHERE pb.first_name ILIKE '%' || p || '%'
           OR pb.last_name  ILIKE '%' || p || '%'
           OR pb.phone      ILIKE '%' || p || '%';
END;
$$ LANGUAGE plpgsql;


-- 2. Вывод контактов с пагинацией
CREATE OR REPLACE FUNCTION get_contacts_paginated(page_num INT, page_size INT)
RETURNS TABLE(id INT, first_name VARCHAR, last_name VARCHAR, phone VARCHAR) AS $$
BEGIN
    RETURN QUERY
        SELECT pb.id, pb.first_name, pb.last_name, pb.phone
        FROM phonebook pb
        ORDER BY pb.first_name
        LIMIT page_size OFFSET (page_num - 1) * page_size;
END;
$$ LANGUAGE plpgsql;
