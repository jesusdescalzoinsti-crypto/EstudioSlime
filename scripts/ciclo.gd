extends Node2D
# Escena del ciclo del slime (ciclo.tscn), para generar la hoja de sprites

func _ready() -> void:
	$Slime.animation_looped.connect(_fin_ciclo)


func _fin_ciclo() -> void:
	# Termina al acabar la primera vuelta del ciclo (0,6 s)
	if OS.has_feature("movie"):
		get_tree().quit()
