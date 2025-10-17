import React from 'react'
import { Eye, Edit, Play, Pause, Trash2, MoreVertical } from 'lucide-react'

interface ActionIconsProps {
  onView?: () => void;
  onEdit?: () => void;
  onPlay?: () => void;
  onPause?: () => void;
  onDelete?: () => void;
  onMore?: () => void;
  status?: 'published' | 'draft' | 'paused' | 'archived';
  showPlayPause?: boolean;
}

export const ActionIcons: React.FC<ActionIconsProps> = ({
  onView,
  onEdit,
  onPlay,
  onPause,
  onDelete,
  onMore,
  status,
  showPlayPause = true
}) => {
  return (
    <div className="flex items-center space-x-2">
      {onView && (
        <button 
          onClick={onView}
          className="text-blue-600 hover:text-blue-800 p-1 rounded transition-colors"
          title="Ver detalles"
        >
          <Eye className="w-4 h-4" />
        </button>
      )}
      
      {onEdit && (
        <button 
          onClick={onEdit}
          className="text-gray-600 hover:text-gray-800 p-1 rounded transition-colors"
          title="Editar"
        >
          <Edit className="w-4 h-4" />
        </button>
      )}
      
      {showPlayPause && status === 'published' && onPause && (
        <button 
          onClick={onPause}
          className="text-orange-600 hover:text-orange-800 p-1 rounded transition-colors"
          title="Pausar"
        >
          <Pause className="w-4 h-4" />
        </button>
      )}
      
      {showPlayPause && status !== 'published' && onPlay && (
        <button 
          onClick={onPlay}
          className="text-green-600 hover:text-green-800 p-1 rounded transition-colors"
          title="Publicar"
        >
          <Play className="w-4 h-4" />
        </button>
      )}
      
      {onDelete && (
        <button 
          onClick={onDelete}
          className="text-red-600 hover:text-red-800 p-1 rounded transition-colors"
          title="Eliminar"
        >
          <Trash2 className="w-4 h-4" />
        </button>
      )}
      
      {onMore && (
        <button 
          className="text-gray-400 hover:text-gray-600 p-1 rounded transition-colors"
          title="Más opciones"
        >
          <MoreVertical className="w-4 h-4" />
        </button>
      )}
    </div>
  );
};
