import { Link, useLoaderData } from "react-router";
import { useMemo, useState } from "react";
import {
  useReactTable,
  getCoreRowModel,
  getFilteredRowModel,
  getPaginationRowModel,
  flexRender,
  createColumnHelper,
  type ColumnDef,
  type PaginationState,
} from "@tanstack/react-table";
import type { Route } from "./+types/index";

type Professional = {
  full_name: string;
  email: string;
  phone: string;
  job_title: string;
  company_name: string;
  source: string;
};

export function meta({}: Route.MetaArgs) {
  return [
    { title: "Professionals" },
    { name: "description", content: "View all professionals" },
  ];
}

export async function loader({}: Route.LoaderArgs) {
  try {
    const response = await fetch("http://localhost:8000/api/professionals");
    
    if (!response.ok) {
      console.error("Failed to fetch professionals");
      return { professionals: [] };
    }
    
    const data = await response.json();
    return { professionals: data };
  } catch (error) {
    console.error("Error fetching professionals:", error);
    return { professionals: [] };
  }
}

export default function Professional() {
  const { professionals } = useLoaderData<typeof loader>();
  const [sourceFilter, setSourceFilter] = useState<string>("all");
  const [pagination, setPagination] = useState<PaginationState>({
    pageIndex: 0,
    pageSize: 10,
  });

  const columnHelper = createColumnHelper<Professional>();

  const columns = useMemo<ColumnDef<Professional, any>[]>(
    () => [
      columnHelper.accessor("full_name", {
        header: "Name",
        cell: (info) => info.getValue(),
      }),
      columnHelper.accessor("email", {
        header: "Email",
        cell: (info) => info.getValue(),
      }),
      columnHelper.accessor("phone", {
        header: "Phone",
        cell: (info) => info.getValue(),
      }),
      columnHelper.accessor("job_title", {
        header: "Job Title",
        cell: (info) => info.getValue(),
      }),
      columnHelper.accessor("company_name", {
        header: "Company",
        cell: (info) => info.getValue(),
      }),
      columnHelper.accessor("source", {
        header: "Source",
        cell: (info) => (
          <span className="capitalize">{info.getValue()}</span>
        ),
      }),
    ],
    [columnHelper]
  );

  const filteredData = useMemo(() => {
    if (sourceFilter === "all") {
      return professionals;
    }
    return professionals.filter((prof: Professional) => prof.source === sourceFilter);
  }, [professionals, sourceFilter]);

  const table = useReactTable({
    data: filteredData,
    columns,
    getCoreRowModel: getCoreRowModel(),
    getFilteredRowModel: getFilteredRowModel(),
    getPaginationRowModel: getPaginationRowModel(),
    onPaginationChange: setPagination,
    state: {
      pagination,
    },
  });

  return (
    <div className="bg-gray-950 min-h-[calc(100vh-4rem)] py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-7xl mx-auto">
        <div className="bg-gray-900 rounded-lg shadow-xl border border-gray-800 p-8">
          <div className="flex justify-between items-center mb-6">
            <h1 className="text-2xl font-bold text-gray-100">
              Professionals
            </h1>
            <Link
              to="/professionals/add"
              className="bg-blue-600 text-white py-2 px-4 rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 focus:ring-offset-gray-900 transition-colors duration-200"
            >
              Add +
            </Link>
          </div>

          <div className="mb-6">
            <label htmlFor="source-filter" className="block text-sm font-medium text-gray-300 mb-2">
              Filter by Source
            </label>
            <select
              id="source-filter"
              value={sourceFilter}
              onChange={(e) => setSourceFilter(e.target.value)}
              className="px-4 py-2 bg-gray-800 border border-gray-700 rounded-md text-gray-100 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
            >
              <option value="all">All Sources</option>
              <option value="direct">Direct</option>
              <option value="internal">Internal</option>
              <option value="partner">Partner</option>
            </select>
          </div>

          {filteredData.length === 0 ? (
            <div className="text-center py-12">
              <p className="text-gray-400 text-lg mb-4">
                {professionals.length === 0 
                  ? "No professionals found" 
                  : "No professionals match the selected filter"}
              </p>
              <p className="text-gray-500 text-sm">
                {professionals.length === 0 
                  ? "Add your first professional to get started"
                  : "Try selecting a different source filter"}
              </p>
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  {table.getHeaderGroups().map((headerGroup) => (
                    <tr key={headerGroup.id} className="border-b border-gray-700">
                      {headerGroup.headers.map((header) => (
                        <th
                          key={header.id}
                          className="px-4 py-3 text-left text-sm font-semibold text-gray-300"
                        >
                          {header.isPlaceholder
                            ? null
                            : flexRender(
                                header.column.columnDef.header,
                                header.getContext()
                              )}
                        </th>
                      ))}
                    </tr>
                  ))}
                </thead>
                <tbody>
                  {table.getRowModel().rows.map((row) => (
                    <tr
                      key={row.id}
                      className="border-b border-gray-800 hover:bg-gray-800/50 transition-colors"
                    >
                      {row.getVisibleCells().map((cell) => (
                        <td
                          key={cell.id}
                          className="px-4 py-3 text-sm text-gray-300"
                        >
                          {flexRender(
                            cell.column.columnDef.cell,
                            cell.getContext()
                          )}
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}

          {filteredData.length > 0 && (
            <div className="mt-6 flex items-center justify-between">
              <div className="flex items-center gap-4">
                <div className="flex items-center gap-2">
                  <span className="text-sm text-gray-300">Rows per page:</span>
                  <select
                    value={pagination.pageSize}
                    onChange={(e) => {
                      const value = e.target.value;
                      setPagination({
                        pageIndex: 0,
                        pageSize: value === "all" ? filteredData.length : Number(value),
                      });
                    }}
                    className="px-3 py-1 bg-gray-800 border border-gray-700 rounded-md text-gray-100 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                  >
                    <option value="10">10</option>
                    <option value="20">20</option>
                    <option value="50">50</option>
                    <option value="all">All</option>
                  </select>
                </div>
                <span className="text-sm text-gray-400">
                  Showing {table.getRowModel().rows.length} of {filteredData.length} results
                </span>
              </div>

              <div className="flex items-center gap-2">
                <button
                  onClick={() => table.setPageIndex(0)}
                  disabled={!table.getCanPreviousPage()}
                  className="px-3 py-1 bg-gray-800 border border-gray-700 rounded-md text-gray-300 text-sm hover:bg-gray-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
                >
                  First
                </button>
                <button
                  onClick={() => table.previousPage()}
                  disabled={!table.getCanPreviousPage()}
                  className="px-3 py-1 bg-gray-800 border border-gray-700 rounded-md text-gray-300 text-sm hover:bg-gray-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
                >
                  Previous
                </button>
                <span className="text-sm text-gray-300 px-2">
                  Page {table.getState().pagination.pageIndex + 1} of {table.getPageCount()}
                </span>
                <button
                  onClick={() => table.nextPage()}
                  disabled={!table.getCanNextPage()}
                  className="px-3 py-1 bg-gray-800 border border-gray-700 rounded-md text-gray-300 text-sm hover:bg-gray-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
                >
                  Next
                </button>
                <button
                  onClick={() => table.setPageIndex(table.getPageCount() - 1)}
                  disabled={!table.getCanNextPage()}
                  className="px-3 py-1 bg-gray-800 border border-gray-700 rounded-md text-gray-300 text-sm hover:bg-gray-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
                >
                  Last
                </button>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

