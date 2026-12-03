USE sistema_perritos;
START TRANSACTION;
INSERT INTO adoptante (ci,nombre,apellido,telefono,direccion,correo) VALUES
('1234567','Juan','Perez','71234567','Sopocachi','juan@example.com'),
('8765432','Maria','Flores','72345678','Miraflores','maria@example.com'),
('6543210','Carlos','Mendoza','73456789','Obrajes','carlos@example.com'),
('7654321-1A','Ana','Vargas','74567890','Calacoto','ana@example.com'),
('0123456','Luis','Quispe','75678901','Villa Fatima',NULL),
('9876543','Sofia','Rojas','76789012','Achumani','sofia@example.com');
INSERT INTO hogar_temporal (ci_responsable,nombre_responsable,telefono,direccion,capacidad) VALUES
('2345678','Pedro Mamani','70123456','Sopocachi',2),
('3456789','Laura Castro','70234567','Miraflores',3),
('4567890','Daniel Lopez','70345678','Obrajes',1),
('5678901','Elena Garcia','70456789','Calacoto',4);
INSERT INTO perro (nombre,raza,edad,sexo,tamano,estado,ubicacion,fecha_registro) VALUES
('Max','Labrador',3,'Macho','Grande','Disponible','Albergue',CURDATE()-INTERVAL 60 DAY),
('Luna','Mestizo',2,'Hembra','Mediano','Disponible','Albergue',CURDATE()-INTERVAL 55 DAY),
('Rocky','Pastor alemán',4,'Macho','Grande','Disponible','Albergue',CURDATE()-INTERVAL 50 DAY),
('Bella','Poodle',1,'Hembra','Pequeño','Disponible','Albergue',CURDATE()-INTERVAL 45 DAY),
('Toby','Chihuahua',2,'Macho','Pequeño','Disponible','Albergue',CURDATE()-INTERVAL 40 DAY),
('Nala','Akita',3,'Hembra','Grande','Disponible','Albergue',CURDATE()-INTERVAL 35 DAY),
('Coco','Beagle',5,'Macho','Mediano','Disponible','Albergue',CURDATE()-INTERVAL 30 DAY),
('Simba','Golden retriever',2,'Macho','Grande','Hogar Temporal','Sopocachi',CURDATE()-INTERVAL 28 DAY),
('Mia','Schnauzer',3,'Hembra','Pequeño','Hogar Temporal','Sopocachi',CURDATE()-INTERVAL 27 DAY),
('Bruno','Boxer',4,'Macho','Grande','Hogar Temporal','Miraflores',CURDATE()-INTERVAL 26 DAY),
('Kira','Husky siberiano',2,'Hembra','Grande','Hogar Temporal','Obrajes',CURDATE()-INTERVAL 25 DAY),
('Zeus','Rottweiler',5,'Macho','Grande','Adoptado','Sopocachi',CURDATE()-INTERVAL 24 DAY),
('Lola','Pug',2,'Hembra','Pequeño','Adoptado','Miraflores',CURDATE()-INTERVAL 23 DAY),
('Duke','Pitbull',3,'Hembra','Mediano','Adoptado','Obrajes',CURDATE()-INTERVAL 22 DAY),
('Daisy','Dálmata',1,'Hembra','Mediano','Adoptado','Calacoto',CURDATE()-INTERVAL 21 DAY);
INSERT INTO asignacion_temporal (id_perro,id_hogar,fecha_inicio,fecha_fin,observaciones,finalizada,fecha_cierre) VALUES
(8,1,CURDATE()-INTERVAL 10 DAY,CURDATE()+INTERVAL 20 DAY,'Periodo de adaptacion',0,NULL),
(9,1,CURDATE()-INTERVAL 8 DAY,CURDATE()+INTERVAL 15 DAY,'Hogar temporal activo',0,NULL),
(10,2,CURDATE()-INTERVAL 5 DAY,CURDATE()+INTERVAL 25 DAY,'Seguimiento del perrito',0,NULL),
(11,3,CURDATE()-INTERVAL 15 DAY,CURDATE()-INTERVAL 2 DAY,'Asignacion vencida pendiente de cierre',0,NULL),
(7,4,CURDATE()-INTERVAL 20 DAY,CURDATE()-INTERVAL 5 DAY,'Retorno al albergue',1,CURDATE()-INTERVAL 5 DAY),
(15,2,CURDATE()-INTERVAL 18 DAY,CURDATE()+INTERVAL 10 DAY,'Asignacion finalizada por adopcion',1,CURDATE()-INTERVAL 3 DAY);
INSERT INTO adopcion (id_perro,ci,fecha_adopcion,observaciones) VALUES
(12,'1234567',CURDATE()-INTERVAL 10 DAY,'Adopcion directa desde el albergue'),
(13,'8765432',CURDATE()-INTERVAL 8 DAY,'Adopcion satisfactoria'),
(14,'6543210',CURDATE()-INTERVAL 5 DAY,'Familia con espacio adecuado'),
(15,'7654321-1A',CURDATE()-INTERVAL 3 DAY,'Adopcion desde hogar temporal');
INSERT INTO historial_estados (id_perro,estado_anterior,estado_nuevo,fecha_cambio,motivo)
SELECT id_perro,NULL,'Disponible',fecha_registro,'Registro inicial' FROM perro;
INSERT INTO historial_estados (id_perro,estado_anterior,estado_nuevo,fecha_cambio,motivo) VALUES
(8,'Disponible','Hogar Temporal',CURDATE()-INTERVAL 10 DAY,'Asignacion temporal'),
(9,'Disponible','Hogar Temporal',CURDATE()-INTERVAL 8 DAY,'Asignacion temporal'),
(10,'Disponible','Hogar Temporal',CURDATE()-INTERVAL 5 DAY,'Asignacion temporal'),
(11,'Disponible','Hogar Temporal',CURDATE()-INTERVAL 15 DAY,'Asignacion temporal'),
(7,'Disponible','Hogar Temporal',CURDATE()-INTERVAL 20 DAY,'Asignacion temporal'),
(7,'Hogar Temporal','Disponible',CURDATE()-INTERVAL 5 DAY,'Retorno al albergue'),
(15,'Disponible','Hogar Temporal',CURDATE()-INTERVAL 18 DAY,'Asignacion temporal'),
(12,'Disponible','Adoptado',CURDATE()-INTERVAL 10 DAY,'Adopcion directa'),
(13,'Disponible','Adoptado',CURDATE()-INTERVAL 8 DAY,'Adopcion directa'),
(14,'Disponible','Adoptado',CURDATE()-INTERVAL 5 DAY,'Adopcion directa'),
(15,'Hogar Temporal','Adoptado',CURDATE()-INTERVAL 3 DAY,'Adopcion desde hogar temporal');
COMMIT;
SELECT * FROM adoptante;
SELECT * FROM perro;
SELECT * FROM adopcion;
SELECT * FROM hogar_temporal;
SELECT * FROM asignacion_temporal;
SELECT * FROM historial_estados;
SELECT estado,COUNT(*) AS cantidad FROM perro GROUP BY estado;
