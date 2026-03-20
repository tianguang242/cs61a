CREATE TABLE pizzas AS
  SELECT 'Artichoke' AS name, 12 AS open, 15 AS close UNION
  SELECT 'La Val''s'        , 11        , 22          UNION
  SELECT 'Sliver'           , 11        , 20          UNION
  SELECT 'Cheeseboard'      , 16        , 23          UNION
  SELECT 'Emilia''s'        , 13        , 18;

CREATE TABLE meals AS
  SELECT 'breakfast' AS meal, 11 AS time UNION
  SELECT 'lunch'            , 13         UNION
  SELECT 'dinner'           , 19         UNION
  SELECT 'snack'            , 22;

CREATE TABLE opening AS
  SELECT  name FROM pizzas AS name WHERE open < 13 ORDER BY name DESC

CREATE TABLE study AS
  SELECT name AS name, MAX(14-open, 0) AS duration FROM pizzas ORDER BY duration DESC

CREATE TABLE late AS
  SELECT name || ' closed at ' || close  AS status FROM pizzas WHERE (SELECT time FROM meals WHERE meal = 'snack') <= close

CREATE TABLE double AS
  SELECT a.meal AS first, b.meal AS second, c.name AS name FROM meals AS a, meals AS b, pizzas AS c WHERE (b.time - 6 > a.time) AND (c.open <= a.time) AND (c.close >= b.time)