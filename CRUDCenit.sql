USE Cenit;
GO

-- 1. INSERTAR
CREATE PROCEDURE Catalogo.sp_InsertarCancion
    @id INT, @titulo VARCHAR(150), @duracion INT, @explicita BIT, @estado VARCHAR(50), @idAlbum INT, @idGenero INT
AS
BEGIN
    INSERT INTO Catalogo.Cancion (idCancion,tituloCancion, duracionSeg, esExplicita, estadoPublicacion, Album_idAlbum, Genero_idGenero)
    VALUES (@id, @titulo, @duracion, @explicita, @estado, @idAlbum, @idGenero);
    PRINT 'Canción insertada con éxito';
END
GO

-- 2. CONSULTAR (Todo)
CREATE PROCEDURE Catalogo.sp_ConsultarCanciones
AS
BEGIN
    SELECT idCancion, tituloCancion, duracionSeg, estadoPublicacion FROM Catalogo.Cancion;
END
GO

-- 3. CONSULTAR (por ID)
CREATE PROCEDURE Catalogo.sp_ConsultarCancionPorId
    @id INT
AS
BEGIN
    SELECT 
        idCancion, 
        tituloCancion, 
        duracionSeg, 
        esExplicita, 
        estadoPublicacion, 
        Album_idAlbum, 
        Genero_idGenero
    FROM Catalogo.Cancion
    WHERE idCancion = @id;
END
GO

-- 4. ACTUALIZAR
CREATE PROCEDURE Catalogo.sp_ActualizarCancion
    @id INT, @nuevoTitulo VARCHAR(150), @nuevoEstado VARCHAR(50)
AS
BEGIN
    UPDATE Catalogo.Cancion 
    SET tituloCancion = @nuevoTitulo, estadoPublicacion = @nuevoEstado
    WHERE idCancion = @id;
END
GO

-- 5. ELIMINAR
CREATE PROCEDURE Catalogo.sp_EliminarCancion
    @id INT
AS
BEGIN
    DELETE FROM Catalogo.Cancion WHERE idCancion = @id;
END
GO