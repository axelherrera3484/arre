SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

CREATE DATABASE IF NOT EXISTS `arre` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci;
USE `arre`;

CREATE TABLE `carrito` (
  `idcarrito` int NOT NULL AUTO_INCREMENT,
  `fecha` datetime NOT NULL,
  `total` float NOT NULL,
  `creacion` varchar(50) COLLATE utf8mb4_spanish_ci NOT NULL,
  `estado` varchar(50) COLLATE utf8mb4_spanish_ci NOT NULL,
  `idusuario` int NOT NULL,
  PRIMARY KEY (`idcarrito`),
  KEY `idusuario` (`idusuario`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

CREATE TABLE `compra` (
  `idcompra` int NOT NULL AUTO_INCREMENT,
  `fecha` datetime NOT NULL,
  `total` float NOT NULL,
  `metododepago` varchar(50) COLLATE utf8mb4_spanish_ci NOT NULL,
  `estado` int NOT NULL,
  `imagen` varchar(150) COLLATE utf8mb4_spanish_ci NOT NULL,
  `idusuario` int NOT NULL,
  `idcarrito` int NOT NULL,
  PRIMARY KEY (`idcompra`),
  KEY `idusuario` (`idusuario`),
  KEY `idcarrito` (`idcarrito`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

CREATE TABLE `contiene` (
  `idcontiene` int NOT NULL AUTO_INCREMENT,
  `cantidad` int NOT NULL,
  `precioun` float NOT NULL,
  `idusuario` int NOT NULL,
  `idproducto` int NOT NULL,
  PRIMARY KEY (`idcontiene`),
  KEY `idusuario` (`idusuario`),
  KEY `idproducto` (`idproducto`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

CREATE TABLE `genera` (
  `idgenera` int NOT NULL AUTO_INCREMENT,
  `idusuario` int NOT NULL,
  `idproducto` int NOT NULL,
  `fechagestion` date NOT NULL,
  `accion` varchar(50) COLLATE utf8mb4_spanish_ci NOT NULL,
  PRIMARY KEY (`idgenera`),
  KEY `idusuario` (`idusuario`),
  KEY `idproducto` (`idproducto`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

CREATE TABLE `producto` (
  `idproducto` int NOT NULL AUTO_INCREMENT,
  `nombre` varchar(250) COLLATE utf8mb4_spanish_ci NOT NULL,
  `tipo` varchar(100) COLLATE utf8mb4_spanish_ci NOT NULL,
  `precio` float NOT NULL,
  `stock` float NOT NULL,
  `descripcion` varchar(150) COLLATE utf8mb4_spanish_ci NOT NULL,
  `imagen` varchar(150) COLLATE utf8mb4_spanish_ci NOT NULL,
  `idusuario` int NOT NULL,
  PRIMARY KEY (`idproducto`),
  KEY `idusuario` (`idusuario`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

CREATE TABLE `tiene` (
  `idtiene` int NOT NULL AUTO_INCREMENT,
  `idusuario` int NOT NULL,
  `idcompra` int NOT NULL,
  PRIMARY KEY (`idtiene`),
  KEY `idusuario` (`idusuario`),
  KEY `idcompra` (`idcompra`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

CREATE TABLE `usuario` (
  `idusuario` int NOT NULL AUTO_INCREMENT,
  `nombre` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL,
  `correo` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL,
  `clave` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL,
  `perfil` char(1) CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci NOT NULL DEFAULT 'U',
  PRIMARY KEY (`idusuario`),
  UNIQUE KEY `correo` (`correo`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

INSERT INTO `usuario` (`idusuario`, `nombre`, `correo`, `clave`, `perfil`) VALUES
(1, 'Administrador ARRE', 'admin@arre.com', 'scrypt:32768:8:1$7q2x9L8vP4mN1kR5$e4f5a8c9b2d1e0f3a6b9c8d7e4f1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3c4d5', 'A'),
(2, 'Cliente ARRE', 'cliente@arre.com', 'scrypt:32768:8:1$7q2x9L8vP4mN1kR5$e4f5a8c9b2d1e0f3a6b9c8d7e4f1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3c4d5', 'U');

INSERT INTO `producto` (`idproducto`, `nombre`, `tipo`, `precio`, `stock`, `descripcion`, `imagen`, `idusuario`) VALUES
(1, 'Collar Brillo Lunar', 'Dama', 1250, 15, 'Collar delicado en plata ley .925 con baño de oro de 14k y dije lunar.', 'collar_lunar.jpg', 1),
(2, 'Anillo Órbita Minimal', 'Unisex', 890, 25, 'Anillo contemporáneo de acero inoxidable cepillado con acabado satinado.', 'anillo_orbita.jpg', 1),
(3, 'Brazalete Constelación', 'Caballero', 1480, 12, 'Esclava rígida para caballero en acero quirúrgico negro mate.', 'brazalete_constelacion.jpg', 1),
(4, 'Aretes Destello Áureo', 'Dama', 760, 20, 'Arracadas medianas ligeras con circonias engastadas a mano.', 'aretes_destello.jpg', 1);

COMMIT;